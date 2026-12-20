# Scrum

## Milestones

| Milestone | Due | Issues | Status |
|---|---|---|---|
| Phase 1 | Dec 2, 2026 | #1 setup, #2 add, #3 done, #4 delete, #5 readme, #10 empty task bug | done |
| Phase 2 | final lab | #6 edit, #7 clear done, #8 due dates, #14 search, #15 tasks left, #16 deploy, #17 priority, #18 filter, #19 undo, #20 SRS, #21 UML, #22 scrum notes, #26 css, #28 login, #29 dashboard, #30 calendar, #32 upcoming list | almost done |

The backlog is on our GitHub project board (Todo / In Progress / Done).

## Meeting notes

### Meeting 1 - Nov 27 (Phase 1)
- Picked the idea: a to-do list web app with Flask.
- Kareem T. sets up the repo, board, CI and the main page.
- Split Phase 1: Kareem E. add task, Zakii mark done, Aly delete.
- Bug found later: empty tasks could be added (#10), fixed by Aly.
- Blockers: merge conflicts in app.py, fixed by pulling main first.

### Meeting 2 - Dec 20 (Phase 2)
- Phase 2 split, every feature on its own branch and reviewed before merge:
  - Kareem T.: search, tasks left, deploy, SRS, upcoming list, scrum notes
  - Kareem E.: edit task, priority, login page
  - Zakii: css, clear done, undo done, calendar, UML diagrams
  - Aly: filter, due dates, dashboard
- Feedback: the page looked too simple, so we added css, login, a weekly dashboard and a calendar with an upcoming list.
- Blockers: Render asked for a card, so we deploy on PythonAnywhere. OneDrive kept locking git on one laptop, fixed by moving the project out of it.
