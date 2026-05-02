import pytest
import database.db as db_module
from app import app as flask_app
from database.db import init_db


@pytest.fixture()
def app(tmp_path, monkeypatch):
    db_file = tmp_path / "test_spendly.db"
    monkeypatch.setattr(db_module, "DB_PATH", str(db_file))
    flask_app.config.update({"TESTING": True, "SECRET_KEY": "test-secret"})
    init_db()
    yield flask_app


@pytest.fixture()
def client(app):
    return app.test_client()
