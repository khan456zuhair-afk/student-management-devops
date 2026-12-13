from flask import Blueprint, flash, jsonify, redirect, render_template, request, url_for
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError

from app import db
from app.models import Student

bp = Blueprint("main", __name__)


def _parse_and_validate_student_form(
    form_data, exclude_student_id: int | None = None
) -> tuple[dict | None, str | None]:
    """Validate student form fields and check for duplicate roll numbers."""
    name = form_data.get("name", "").strip()
    roll_number = form_data.get("roll_number", "").strip()
    email = form_data.get("email", "").strip()
    department = form_data.get("department", "").strip()
    semester_raw = form_data.get("semester", "").strip()

    if not all([name, roll_number, email, department, semester_raw]):
        return None, "All fields (Name, Roll Number, Email, Department, and Semester) are required."

    if "@" not in email or "." not in email.split("@")[-1]:
        return None, "Please provide a valid email address."

    try:
        semester = int(semester_raw)
    except ValueError:
        return None, "Semester must be a valid whole number."

    if semester < 1 or semester > 12:
        return None, "Semester must be between 1 and 12."

    existing_query = Student.query.filter_by(roll_number=roll_number)
    if exclude_student_id is not None:
        existing_query = existing_query.filter(Student.id != exclude_student_id)
    if existing_query.first() is not None:
        return None, f"A student with roll number '{roll_number}' already exists."

    return {
        "name": name,
        "roll_number": roll_number,
        "email": email,
        "department": department,
        "semester": semester,
    }, None


@bp.get("/health")
def health():
    """Return JSON health status for the service and database."""
    try:
        db.session.execute(text("SELECT 1"))
        return jsonify({"status": "ok", "database": "connected", "version": "1.0"}), 200
    except Exception as exc:
        return jsonify({"status": "error", "database": str(exc), "version": "1.0"}), 503


@bp.get("/")
def index():
    """Render the student directory page."""
    students = Student.query.order_by(Student.id.asc()).all()
    return render_template("index.html", students=students)


@bp.route("/students/add", methods=["GET", "POST"])
def add_student():
    """Display the add-student form and create a new student record."""
    if request.method == "POST":
        data, error = _parse_and_validate_student_form(request.form)
        if error:
            flash(error, "error")
            return render_template("add.html", form_data=request.form), 400

        student = Student(**data)
        db.session.add(student)
        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            flash(f"A student with roll number '{data['roll_number']}' already exists.", "error")
            return render_template("add.html", form_data=request.form), 400

        flash(f"Student '{student.name}' added successfully.", "success")
        return redirect(url_for("main.index"))

    return render_template("add.html", form_data={})
