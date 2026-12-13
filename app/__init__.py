import os

from dotenv import load_dotenv
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def _resolve_database_url() -> str:
    """Return DATABASE_URL from environment (normalized) or local SQLite fallback."""
    database_url = os.environ.get("DATABASE_URL", "").strip()
    if database_url:
        if database_url.startswith("postgres://"):
            return database_url.replace("postgres://", "postgresql+psycopg2://", 1)
        if database_url.startswith("postgresql://"):
            return database_url.replace("postgresql://", "postgresql+psycopg2://", 1)
        return database_url

    base_dir = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))
    return f"sqlite:///{os.path.join(base_dir, 'students.db')}"


def create_app(test_config: dict | None = None) -> Flask:
    """Application factory for the Student Management System."""
    load_dotenv()

    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("SECRET_KEY") or os.urandom(32),
        SQLALCHEMY_DATABASE_URI=_resolve_database_url(),
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
    )

    if test_config is not None:
        app.config.from_mapping(test_config)

    db.init_app(app)

    from app import models  # noqa: F401
    from app.routes import bp

    app.register_blueprint(bp)

    # Workers set SKIP_DB_CREATE_ALL=1 after single-process schema initialization
    if os.environ.get("SKIP_DB_CREATE_ALL") != "1":
        with app.app_context():
            db.create_all()

    return app
