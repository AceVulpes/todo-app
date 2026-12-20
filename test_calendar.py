from app import save_tasks


def test_calendar_on_main_page(client):
    save_tasks([{"title": "Exam", "done": False, "priority": "high", "due": "2026-12-25"}])
    page = client.get("/?month=2026-12").data
    assert b"December 2026" in page
    assert b'<div class="ev  high">Exam</div>' in page


def test_calendar_prev_next(client):
    page = client.get("/?month=2026-12").data
    assert b"month=2026-11" in page
    assert b"November" in page
    assert b"month=2027-01" in page