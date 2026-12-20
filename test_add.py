from app import load_tasks


def test_add_task(client):
    client.post("/add", data={"title": "Buy milk"})
    assert load_tasks() == [{"title": "Buy milk", "done": False, "priority": "low", "due": ""}]