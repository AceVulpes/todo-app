import pytest

from app import app


@pytest.fixture
def client(tmp_path):
    app.config["TASKS_FILE"] = str(tmp_path / "tasks.json")
    return app.test_client()
