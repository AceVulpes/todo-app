# Software Requirements Specification - todo-app

## 1. Introduction

### 1.1 Purpose
This document describes the requirements for todo-app, a simple to-do list web app made for our software project course.

### 1.2 Scope
todo-app lets a user keep a list of tasks in the browser. The user can add, edit, delete, search and filter tasks, mark them as done and give them a priority and a due date. The app runs on a Flask server and is deployed online.

### 1.3 Team
| Member | GitHub |
|---|---|
| Kareem Tarek | AceVulpes |
| Kareem Elhawwari | KareemElhawwari |
| Ahmed Zaki | ahmmedzakii |
| Aly Yasser | AlyYasser334 |

### 1.4 Definitions
- Task: one item in the list. It has a title, a done flag, a priority and a due date.
- Active task: a task that is not done yet.
- CI/CD: GitHub Actions runs the tests on every push and deploys the app when main changes.

## 2. Overall Description

### 2.1 Product perspective
It is a web app with a backend (Python, Flask) and a frontend (HTML pages rendered by Flask). Tasks are saved in a JSON file on the server.

### 2.2 Users
There is one type of user: anyone who opens the website and wants to manage their tasks. No login.

### 2.3 Operating environment
- Any modern browser (Chrome, Firefox, Edge)
- Server: Python 3.12, Flask, gunicorn
- Hosting: Render

## 3. Functional Requirements

| ID | Requirement | Issue |
|---|---|---|
| FR1 | The system shall show the list of all tasks on the main page. | #1 |
| FR2 | The user shall be able to add a new task by typing a title. | #2 |
| FR3 | The system shall not add a task with an empty title. | #10 |
| FR4 | The user shall be able to mark a task as done. Done tasks are shown crossed out. | #3 |
| FR5 | The user shall be able to delete a task. | #4 |
| FR6 | The user shall be able to edit the title of a task. | #6 |
| FR7 | The user shall be able to delete all done tasks at once. | #7 |
| FR8 | The user shall be able to set a due date when adding a task. | #8 |
| FR9 | The user shall be able to search tasks by title. | #14 |
| FR10 | The system shall show how many tasks are left (not done). | #15 |
| FR11 | The user shall be able to set a priority (low, medium, high) when adding a task. | #17 |
| FR12 | The user shall be able to show all, only active, or only done tasks. | #18 |
| FR13 | The user shall be able to undo a done task. | #19 |
| FR14 | Tasks shall still be there after refreshing the page. | #1 |
