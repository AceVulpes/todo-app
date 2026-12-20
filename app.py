import json
from datetime import date, timedelta
import os

from flask import Flask, redirect, render_template, request, session
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.config["TASKS_FILE"] = "tasks.json"
app.config["USERS_FILE"] = "users.json"
app.secret_key = os.environ.get("SECRET_KEY", "dev")

def load_tasks():
    path = app.config["TASKS_FILE"]
    if not os.path.exists(path):
        return []
    with open(path) as f:
        return json.load(f)


def save_tasks(tasks):
    with open(app.config["TASKS_FILE"], "w") as f:
        json.dump(tasks, f, indent=2)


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

@app.route("/")
def index():
    q = request.args.get("q", "").strip()
    tasks = load_tasks()
    for i in range(len(tasks)):
        tasks[i]["id"] = i
    left = 0
    for t in tasks:
        if not t["done"]:
            left += 1
    total = len(tasks)
    percent = 0
    if total > 0:
        percent = (total - left) * 100 // total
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
    return render_template("index.html", tasks=tasks, q=q, left=left, percent=percent)

@app.route("/add", methods=["POST"])
def add():
    title = request.form["title"].strip()
    if title:
        tasks = load_tasks()
        tasks.append({
            "title": title,
            "done": False,
            "priority": request.form.get("priority", "low"),
            "due": request.form.get("due", ""),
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
