# Diagrams

## Use Case Diagram

```mermaid
flowchart LR
    user((User))
    subgraph TaskBoard
        uc1([View tasks])
        uc2([Add task])
        uc3([Edit task])
        uc4([Delete task])
        uc5([Mark as done])
        uc6([Undo done])
        uc7([Clear done tasks])
        uc8([Search tasks])
        uc9([Filter tasks])
        uc10([Set priority])
        uc11([Set due date])
        uc15([View weekly dashboard])
        uc16([View calendar and upcoming list])
        uc12([Register])
        uc13([Login])
        uc14([Logout])
    end
    user --- uc12
    user --- uc13
    user --- uc14
    user --- uc1
    user --- uc2
    user --- uc3
    user --- uc4
    user --- uc5
    user --- uc6
    user --- uc7
    user --- uc8
    user --- uc9
    user --- uc15
    user --- uc16
    uc2 -. include .-> uc10
    uc2 -. include .-> uc11
    uc1 -. include .-> uc13
```

## Class Diagram

```mermaid
classDiagram
    class Task {
        +str title
        +bool done
        +str priority
        +str due
    }
    class User {
        +str username
        +str password_hash
    }
    class UserStorage {
        +str USERS_FILE
        +load_users() dict
        +save_users(users)
    }
    class TaskStorage {
        +str TASKS_FILE
        +load_tasks() list
        +save_tasks(tasks)
    }
    class App {
        +need_login()
        +login()
        +register()
        +logout()
        +index()
        +add()
        +edit(i)
        +delete(i)
        +done(i)
        +undo(i)
        +clear()
        +calendar_data(month)
        +upcoming_tasks()
    }
    App --> TaskStorage : uses
    App --> UserStorage : uses
    UserStorage "1" o-- "*" User : stores
    TaskStorage "1" o-- "*" Task : stores
```

## Sequence Diagram - Login

```mermaid
sequenceDiagram
    actor User
    participant Browser
    participant Flask as Flask app
    participant File as users.json
    User->>Browser: opens the site
    Browser->>Flask: GET /
    Flask-->>Browser: not logged in, redirect to /login
    User->>Browser: types username and password
    Browser->>Flask: POST /login
    Flask->>File: load_users()
    File-->>Flask: users and password hashes
    alt password is right
        Flask-->>Browser: save user in session, redirect to /
    else wrong
        Flask-->>Browser: login page with "Wrong username or password"
    end
```

## Sequence Diagram - Add task

```mermaid
sequenceDiagram
    actor User
    participant Browser
    participant Flask as Flask app
    participant File as tasks.json
    User->>Browser: types title and clicks Add
    Browser->>Flask: POST /add
    alt title is empty
        Flask-->>Browser: redirect to /
    else title is ok
        Flask->>File: load_tasks()
        File-->>Flask: list of tasks
        Flask->>File: save_tasks(new list)
        Flask-->>Browser: redirect to /
    end
    Browser->>Flask: GET /
    Flask->>File: load_tasks()
    File-->>Flask: list of tasks
    Flask-->>Browser: HTML page
    Browser-->>User: shows the new task
```

## Sequence Diagram - Mark task as done

```mermaid
sequenceDiagram
    actor User
    participant Browser
    participant Flask as Flask app
    participant File as tasks.json
    User->>Browser: clicks Done
    Browser->>Flask: POST /done/i
    Flask->>File: load_tasks()
    Flask->>File: save_tasks() with done = true
    Flask-->>Browser: redirect to /
    Browser-->>User: task is crossed out
```

## Activity Diagram - Add task

```mermaid
flowchart TD
    a([Start]) --> b[User types a title]
    b --> c[User picks priority and due date]
    c --> d[User clicks Add]
    d --> e{Is the title empty?}
    e -- yes --> f[Ignore it]
    e -- no --> g[Save the task]
    f --> h[Show the list]
    g --> h
    h --> i([End])
```

## Architecture / Deployment

```mermaid
flowchart LR
    dev[Developer] -- push / PR --> gh[GitHub repo]
    gh --> ci[GitHub Actions: run tests]
    ci -- tests pass on main --> server
    subgraph server[PythonAnywhere]
        wsgi[WSGI file: git pull] --> flask[Flask app]
        flask --> json[(tasks.json)]
        flask --> users[(users.json)]
    end
    server -- git pull --> gh
    browser[User's browser] -- HTTPS --> flask
```
