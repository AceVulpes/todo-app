from app import load_tasks


def test_priority(client):
    client.post("/add", data={"title": "Exam", "priority": "high"})
    assert load_tasks()[0]["priority"] == "high"
    assert b">high<" in client.get("/").data