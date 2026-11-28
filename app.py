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
    return render_template("index.html", tasks=load_tasks())


if __name__ == "__main__":
    app.run(debug=True)
