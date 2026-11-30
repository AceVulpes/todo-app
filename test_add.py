from app import load_tasks


def test_add_task(client):
    client.post("/add", data={"title": "Buy milk"})
    assert load_tasks() == [{"title": "Buy milk", "done": False}]

def test_empty_task_is_ignored(client):
    client.post("/add", data={"title": "   "})
    assert load_tasks() == []