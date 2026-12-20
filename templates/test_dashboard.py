from datetime import date

from app import save_tasks


def test_dashboard_for_a_week(client):
    # week of Sun 5 Jan 2020 - Sat 11 Jan 2020
    save_tasks([
        {"title": "A", "done": True, "priority": "high", "due": "2020-01-06"},
        {"title": "B", "done": False, "priority": "high", "due": "2020-01-07"},
        {"title": "C", "done": False, "priority": "low", "due": "2020-01-11"},
        {"title": "D", "done": False, "priority": "low", "due": "2020-02-01"},
    ])
    page = client.get("/?week=2020-01-05").data
    assert b"Week of 05 Jan - 11 Jan 2020" in page
    assert b"<b>3</b>Due this week" in page
    assert b"<b>1</b>Done" in page
    assert b"<b>2</b>Left" in page
    assert b"<b>1</b>High priority" in page
    assert b"<b>2</b>Overdue" in page
    assert b"week=2019-12-29" in page
    assert b"week=2020-01-12" in page


def test_this_week_has_today(client):
    save_tasks([{"title": "Today", "done": False, "priority": "low", "due": date.today().isoformat()}])
    page = client.get("/").data
    assert b"<b>1</b>Due this week" in page
    assert b"<b>0</b>Overdue" in page