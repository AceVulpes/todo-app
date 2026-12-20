from app import save_tasks


def test_tasks_left(client):
    save_tasks([
        {"title": "A", "done": False},
        {"title": "B", "done": True},
        {"title": "C", "done": False},
    ])
    assert b"2 tasks left" in client.get("/").data
