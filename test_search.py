from app import save_tasks


def test_search(client):
    save_tasks([{"title": "Buy milk", "done": False}, {"title": "Study", "done": False}])
    page = client.get("/?q=milk").data
    assert b"Buy milk" in page
    assert b"Study" not in page


def test_search_keeps_right_index(client):
    save_tasks([{"title": "Buy milk", "done": False}, {"title": "Study", "done": False}])
    assert b"/delete/1" in client.get("/?q=study").data
