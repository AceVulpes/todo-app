from app import load_tasks, save_tasks


def test_delete_task(client):
    save_tasks([{"title": "A", "done": False}, {"title": "B", "done": False}])
    client.post("/delete/0")
    assert load_tasks() == [{"title": "B", "done": False}]