# Software Requirements Specification - todo-app

## 1. Introduction

### 1.1 Purpose
This document describes the requirements for todo-app, a simple to-do list web app made for our software project course.

### 1.2 Scope
todo-app lets a user keep a list of tasks in the browser. The user registers and logs in, then can add, edit, delete, search and filter tasks, mark them as done and give them a priority and a due date. The app runs on a Flask server and is deployed online.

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
It is a web app with a backend (Python, Flask) and a frontend (HTML pages rendered by Flask). Tasks and users are saved in JSON files on the server. Passwords are saved hashed, not as plain text.

### 2.2 Users
There is one type of user: anyone who registers an account on the website. A user has to log in before seeing the tasks.

### 2.3 Operating environment
- Any modern browser (Chrome, Firefox, Edge)
- Server: Python 3.13, Flask
- Hosting: PythonAnywhere (https://kareemtarek.pythonanywhere.com)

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
| FR15 | The user shall be able to register with a username and a password (at least 4 characters). | #28 |
| FR16 | The system shall not allow two users with the same username. | #28 |
| FR17 | The user shall be able to log in and log out. | #28 |
| FR18 | The system shall send users who are not logged in to the login page. | #28 |
| FR19 | The system shall show a weekly dashboard (Sunday to Saturday) with the number of tasks due that week, done, left, high priority and overdue, and let the user go to the previous or next week. | #29 |
| FR20 | The system shall show a timeline of upcoming tasks grouped by due date, with overdue ones marked, next to the calendar on the main page. | #32 |
| FR21 | The system shall show a month calendar with each task on its due date, and let the user go to the previous or next month. | #30 |

## 4. Non-Functional Requirements

| ID | Requirement |
|---|---|
| NFR1 | Usability: a new user should be able to add a task without any help. |
| NFR2 | Performance: pages should load in under 1 second for a normal list (under 100 tasks). |
| NFR3 | Availability: the app should be reachable online through the PythonAnywhere link. |
| NFR4 | Maintainability: every feature has at least one automated test, and all tests run on every push and pull request. |
| NFR5 | Portability: the app works on Windows, Mac and Linux, in any modern browser. |
| NFR6 | Security: passwords are stored hashed, never as plain text. |

## 5. Constraints
- Made with Python and Flask.
- Code is on GitHub, and every change goes through a feature branch and a pull request.
- Hosted on a free plan, so the server can sleep when nobody uses it, and saved tasks can reset when the app is redeployed.

## 6. Assumptions
- All users share the same task list for now.
- The user has an internet connection and a browser.

## 7. Future work
- Give every user their own task list.
- Save tasks in a real database instead of a JSON file.
