from app import save_tasks


def upcoming(page):
    return page.split(b"<h2>Upcoming</h2>")[1].split(b"</aside>")[0]


def test_upcoming_sorted_and_skips_done(client):
    save_tasks([
        {"title": "Later", "done": False, "priority": "low", "due": "2999-02-01"},
        {"title": "Sooner", "done": False, "priority": "low", "due": "2999-01-01"},
        {"title": "Finished", "done": True, "priority": "low", "due": "2999-01-01"},
    ])
    up = upcoming(client.get("/").data)
    assert up.index(b"Sooner") < up.index(b"Later")
    assert b"Finished" not in up
    assert b"Tuesday, 01 January 2999" in up
