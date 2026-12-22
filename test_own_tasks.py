def test_users_have_own_tasks(client):
    client.post("/add", data={"title": "Buy milk"})
    assert b"Buy milk" in client.get("/").data
    client.get("/logout")
    client.post("/register", data={"username": "other", "password": "other"})
    assert b"Buy milk" not in client.get("/").data