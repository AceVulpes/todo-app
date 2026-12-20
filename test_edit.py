from app import load_tasks, save_tasks


def test_edit_task(client):
    save_tasks([{"title": "Buy mlik", "done": False}])
    client.post("/edit/0", data={"title": "Buy milk"})
    assert load_tasks()[0]["title"] == "Buy milk"