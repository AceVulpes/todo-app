from app import save_tasks


def test_tasks_left(client):
    save_tasks([
        {"title": "A", "done": False},
        {"title": "B", "done": True},
        {"title": "C", "done": False},
    ])
    assert b"2 tasks left" in client.get("/").data


def test_progress_bar(client):
    save_tasks([{"title": "A", "done": True}, {"title": "B", "done": False}])
    assert b"width: 50.0%" in client.get("/").data
