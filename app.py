import json
from datetime import date, timedelta
from calendar import Calendar
import os

from flask import Flask, redirect, render_template, request, session
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.config["TASKS_FILE"] = "tasks.json"
app.config["USERS_FILE"] = "users.json"
app.secret_key = os.environ.get("SECRET_KEY", "dev")

def load_all():
    path = app.config["TASKS_FILE"]
    if not os.path.exists(path):
        return {}
    with open(path) as f:
        return json.load(f)


def load_tasks():
    return load_all().get(session["user"], [])


def save_tasks(tasks):
    everyone = load_all()
    everyone[session["user"]] = tasks
    with open(app.config["TASKS_FILE"], "w") as f:
        json.dump(everyone, f, indent=2)

def load_users():
    path = app.config["USERS_FILE"]
    if not os.path.exists(path):
        return {}
    with open(path) as f:
        return json.load(f)


def save_users(users):
    with open(app.config["USERS_FILE"], "w") as f:
        json.dump(users, f, indent=2)


@app.before_request
def need_login():
    if request.endpoint in ["login", "register", "static"]:
        return
    if "user" not in session:
        return redirect("/login")


@app.route("/login", methods=["GET", "POST"])
def login():
    error = ""
    if request.method == "POST":
        username = request.form["username"].strip()
        users = load_users()
        if username in users and check_password_hash(users[username], request.form["password"]):
            session["user"] = username
            return redirect("/")
        error = "Wrong username or password"
    return render_template("login.html", page="Login", error=error)


@app.route("/register", methods=["GET", "POST"])
def register():
    error = ""
    if request.method == "POST":
        username = request.form["username"].strip()
        password = request.form["password"]
        users = load_users()
        if not username or len(password) < 4:
            error = "Username can't be empty and password needs at least 4 characters"
        elif username in users:
            error = "Username already taken"
        else:
            users[username] = generate_password_hash(password)
            save_users(users)
            session["user"] = username
            return redirect("/")
    return render_template("login.html", page="Register", error=error)


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

def calendar_data(month):
    # month looks like "2026-12", if it's empty use this month
    today = date.today()
    if month:
        year = int(month[:4])
        mon = int(month[5:])
    else:
        year = today.year
        mon = today.month

    if mon == 1:
        prev_month = date(year - 1, 12, 1)
    else:
        prev_month = date(year, mon - 1, 1)
    if mon == 12:
        next_month = date(year + 1, 1, 1)
    else:
        next_month = date(year, mon + 1, 1)

    # put every task under its due date, like {"2026-12-25": [task, task]}
    by_day = {}
    for t in load_tasks():
        if t.get("due"):
            if t["due"] not in by_day:
                by_day[t["due"]] = []
            by_day[t["due"]].append(t)

    return {
        "weeks": Calendar(6).monthdatescalendar(year, mon),  # 6 = weeks start on Sunday
        "first": date(year, mon, 1),
        "today": today,
        "prev_month": prev_month,
        "next_month": next_month,
        "by_day": by_day,
    }


def upcoming_tasks():
    # unfinished tasks grouped by due date, only the next 6 dates
    by_day = {}
    for t in load_tasks():
        if t.get("due") and not t["done"]:
            if t["due"] not in by_day:
                by_day[t["due"]] = []
            by_day[t["due"]].append(t)
    upcoming = []
    for day in sorted(by_day):
        upcoming.append([date.fromisoformat(day), by_day[day]])
    return upcoming[:6]


@app.route("/")
def index():
    q = request.args.get("q", "").strip()
    tasks = load_tasks()
    for i in range(len(tasks)):
        tasks[i]["id"] = i

    # the week starts on Sunday
    today = date.today()
    week = request.args.get("week")
    if week:
        start = date.fromisoformat(week)
    else:
        start = today
        while start.weekday() != 6:  # 6 = Sunday
            start = start - timedelta(days=1)
    end = start + timedelta(days=6)

    # count the tasks that are due this week
    w_total = 0
    w_done = 0
    w_high = 0
    w_late = 0
    for t in tasks:
        if not t.get("due"):
            continue
        day = date.fromisoformat(t["due"])
        if day < start or day > end:
            continue
        w_total += 1
        if t["done"]:
            w_done += 1
        else:
            if t.get("priority") == "high":
                w_high += 1
            if day < today:
                w_late += 1

    percent = 0
    if w_total > 0:
        percent = w_done * 100 // w_total

    show = request.args.get("show", "all")
    if show != "all":
        shown = []
        for t in tasks:
            if show == "done" and t["done"]:
                shown.append(t)
            if show == "active" and not t["done"]:
                shown.append(t)
        tasks = shown
    if q:
        found = []
        for t in tasks:
            if q.lower() in t["title"].lower():
                found.append(t)
        tasks = found
    return render_template("index.html", tasks=tasks, q=q, percent=percent,
                           start=start, end=end, w_total=w_total, w_done=w_done,
                           w_high=w_high, w_late=w_late,
                           prev_week=start - timedelta(days=7), next_week=start + timedelta(days=7),
                           cal=calendar_data(request.args.get("month")),
                           upcoming=upcoming_tasks())

@app.route("/add", methods=["POST"])
def add():
    title = request.form["title"].strip()
    due = request.form.get("due", "")
    try:
        date.fromisoformat(due)
    except ValueError:
        due = ""  # empty or not a real date
    if title:
        tasks = load_tasks()
        tasks.append({
            "title": title,
            "done": False,
            "priority": request.form.get("priority", "low"),
            "due": due,
        })
        save_tasks(tasks)
    return redirect("/")

@app.route("/delete/<int:i>", methods=["POST"])
def delete(i):
    tasks = load_tasks()
    tasks.pop(i)
    save_tasks(tasks)
    return redirect("/")

@app.route("/done/<int:i>", methods=["POST"])
def done(i):
    tasks = load_tasks()
    tasks[i]["done"] = True
    save_tasks(tasks)
    return redirect("/")

@app.route("/clear", methods=["POST"])
def clear():
    tasks = []
    for t in load_tasks():
        if not t["done"]:
            tasks.append(t)
    save_tasks(tasks)
    return redirect("/")

@app.route("/undo/<int:i>", methods=["POST"])
def undo(i):
    tasks = load_tasks()
    tasks[i]["done"] = False
    save_tasks(tasks)
    return redirect("/")

@app.route("/edit/<int:i>", methods=["POST"])
def edit(i):
    title = request.form["title"].strip()
    if title:
        tasks = load_tasks()
        tasks[i]["title"] = title
        save_tasks(tasks)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)