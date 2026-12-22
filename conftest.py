import pytest

from app import app, session

@pytest.fixture
def guest(tmp_path):
    # a user that is not logged in, with empty files
    app.config["TASKS_FILE"] = str(tmp_path / "tasks.json")
    app.config["USERS_FILE"] = str(tmp_path / "users.json")
    return app.test_client()


@pytest.fixture
def client(guest):
    guest.post("/register", data={"username": "test", "password": "test"})
    with app.test_request_context():
        session["user"] = "test"
        yield guest