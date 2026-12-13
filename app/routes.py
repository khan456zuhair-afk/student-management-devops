from flask import Blueprint, jsonify
from sqlalchemy import text

from app import db

bp = Blueprint("main", __name__)


@bp.get("/health")
def health():
    """Return JSON health status for the service and database."""
    try:
        db.session.execute(text("SELECT 1"))
        return jsonify({"status": "ok", "database": "connected", "version": "1.0"}), 200
    except Exception as exc:
        return jsonify({"status": "error", "database": str(exc), "version": "1.0"}), 503
