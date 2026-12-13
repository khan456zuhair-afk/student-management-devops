import pytest
from sqlalchemy.pool import StaticPool

from app import create_app, db


@pytest.fixture()
def app():
    """Create a Flask application configured with an isolated in-memory SQLite database."""
    test_app = create_app(
        {
            "TESTING": True,
            "SECRET_KEY": "test-secret-key",
            "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
            "SQLALCHEMY_ENGINE_OPTIONS": {
                "connect_args": {"check_same_thread": False},
                "poolclass": StaticPool,
            },
        }
    )

    with test_app.app_context():
        db.create_all()
        yield test_app
        db.session.remove()
        db.drop_all()


@pytest.fixture()
def client(app):
    """Return a Flask test client backed by the isolated in-memory database."""
    return app.test_client()
