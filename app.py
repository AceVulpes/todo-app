import json
import os

from flask import Flask, redirect, render_template, request

app = Flask(__name__)
app.config["TASKS_FILE"] = "tasks.json"


def load_tasks():
    path = app.config["TASKS_FILE"]
    if not os.path.exists(path):
        return []
    with open(path) as f:
        return json.load(f)


def save_tasks(tasks):
    with open(app.config["TASKS_FILE"], "w") as f:
        json.dump(tasks, f, indent=2)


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
