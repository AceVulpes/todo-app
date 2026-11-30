from app import load_tasks, save_tasks


def test_mark_done(client):
    save_tasks([{"title": "Study", "done": False}])
    client.post("/done/0")
    assert load_tasks()[0]["done"] is True