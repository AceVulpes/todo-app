# Scrum

## Milestones

| Milestone | Due | Issues | Status |
|---|---|---|---|
| Phase 1 | Dec 2, 2026 | #1 setup, #2 add, #3 done, #4 delete, #5 readme, #10 empty task bug | done |
| Phase 2 | final lab | #6 edit, #7 clear done, #8 due dates, #14 search, #15 tasks left, #16 deploy, #17 priority, #18 filter, #19 undo, #20 SRS, #21 UML, #22 scrum notes, #26 css, #28 login, #29 dashboard, #30 calendar, #32 upcoming list | almost done |

The backlog is on our GitHub project board (Todo / In Progress / Done).

## Meeting notes

### Meeting 1 - Nov 27
- Picked the idea: a to-do list web app with Flask.
- Kareem T. sets up the repo, board, CI and the main page.
- Split Phase 1 tasks: Kareem E. add task, Zakii mark done, Aly delete.
- Blockers: none.

### Meeting 2 - Nov 30
- Done: repo + CI (Kareem T.), add task (Kareem E.).
- Doing: delete task (Aly), mark done (Zakii).
- Found a bug: empty tasks can be added. Opened #10 for Aly.
- Blockers: merge conflicts in app.py, fixed by pulling main first.

### Meeting 3 - Dec 2 (after Phase 1 evaluation)
- Phase 1 done: all 6 issues closed, all tests passing.
- Talked about Phase 2: 2 features each, docs, deployment.
- Blockers: none.

### Meeting 4 - Dec 19
- Phase 2 tasks split:
  - Kareem T.: search, tasks left, deploy, SRS
  - Kareem E.: edit task, priority, login page
  - Aly: css, clear done, undo done, calendar, UML diagrams
  - Zakii: filter, due dates, dashboard, upcoming list, scrum notes
- Feedback from the instructor: the page looks too simple. Added css (#26), a login page (#28) a weekly dashboard (#29) and a calendar (#30) and an upcoming list (#32) on the main page.
- Agreed every feature goes on its own branch and gets reviewed before merge.
- Blockers: Render asks for a card, so we moved the deploy to PythonAnywhere.

### Meeting 5 - Dec 20
- Aly couldn't make it, so Aly and Zakii swapped tasks:
  - Zakii: css, clear done, undo done, calendar, UML diagrams
  - Aly: filter, due dates, dashboard, upcoming list, scrum notes
- Done: search, tasks left, deploy, SRS (Kareem T.), css, clear done, undo, UML (Zakii), priority, edit, login (Kareem E.), filter, due dates (Aly).
- Blockers: OneDrive kept locking git on Zakii's laptop, fixed by moving the project to C:\.

### Meeting 6 - Dec 21
- Done: dashboard (Aly), calendar (Zakii). Updated the deploy diagram and SRS for PythonAnywhere.
- Aly already has 3 features, so Kareem T. takes the upcoming list (#32) and the scrum notes (#22).
- Left: upcoming list, then check everything before the final lab.
- Blockers: none.
