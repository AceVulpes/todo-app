from app import save_tasks


def test_empty_list(client):
    assert b"No tasks yet" in client.get("/").data


def test_shows_saved_tasks(client):
    save_tasks([{"title": "Study", "done": False}])
    assert b"Study" in client.get("/").data
