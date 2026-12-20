from app import load_tasks


def test_due_date(client):
    client.post("/add", data={"title": "Exam", "due": "2026-12-25"})
    assert load_tasks()[0]["due"] == "2026-12-25"
    assert b"due 2026-12-25" in client.get("/").data