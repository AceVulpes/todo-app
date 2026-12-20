from app import load_tasks, save_tasks


def test_undo(client):
    save_tasks([{"title": "Study", "done": True}])
    client.post("/undo/0")
    assert load_tasks()[0]["done"] is False