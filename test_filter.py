from app import save_tasks


def test_filter(client):
    save_tasks([{"title": "Study", "done": False}, {"title": "Gym", "done": True}])
    active = client.get("/?show=active").data
    done = client.get("/?show=done").data
    assert b"Study" in active and b"Gym" not in active
    assert b"Gym" in done and b"Study" not in done