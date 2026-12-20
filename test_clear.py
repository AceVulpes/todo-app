from app import load_tasks, save_tasks


def test_clear_done(client):
    save_tasks([{"title": "A", "done": True}, {"title": "B", "done": False}])
    client.post("/clear")
    assert load_tasks() == [{"title": "B", "done": False}]