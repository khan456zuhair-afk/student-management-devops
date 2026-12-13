import pytest

from app import db
from app.models import Student


def _seed_student(
    name: str = "Ali Khan",
    roll_number: str = "CS-101",
    email: str = "ali@example.com",
    department: str = "Computer Science",
    semester: int = 4,
) -> Student:
    """Insert and commit a student record in the active test database."""
    student = Student(
        name=name,
        roll_number=roll_number,
        email=email,
        department=department,
        semester=semester,
    )
    db.session.add(student)
    db.session.commit()
    return student


def test_health_endpoint(client):
    """GET /health returns 200 JSON with ok status and connected database."""
    response = client.get("/health")

    assert response.status_code == 200
    payload = response.get_json()
    assert payload == {"status": "ok", "database": "connected", "version": "1.1"}


def test_add_student_persists_in_database(app, client):
    """POST /students/add validates, redirects, and persists the student in the DB."""
    response = client.post(
        "/students/add",
        data={
            "name": "Ayesha Noor",
            "roll_number": "SE-201",
            "email": "ayesha@example.com",
            "department": "Software Engineering",
            "semester": "3",
        },
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"Ayesha Noor" in response.data
    assert b"SE-201" in response.data

    with app.app_context():
        assert Student.query.count() == 1
        student = Student.query.filter_by(roll_number="SE-201").first()
        assert student is not None
        assert student.name == "Ayesha Noor"
        assert student.email == "ayesha@example.com"
        assert student.department == "Software Engineering"
        assert student.semester == 3


def test_view_students_displays_database_records(app, client):
    """GET / lists all students stored in the database and renders footer version."""
    with app.app_context():
        _seed_student(name="Ali Khan", roll_number="CS-101", email="ali@example.com")
        _seed_student(name="Sara Ahmed", roll_number="CS-102", email="sara@example.com")
        assert Student.query.count() == 2

    response = client.get("/")

    assert response.status_code == 200
    assert b"Ali Khan" in response.data
    assert b"CS-101" in response.data
    assert b"Sara Ahmed" in response.data
    assert b"CS-102" in response.data
    assert b"Total Students: <strong>2</strong>" in response.data
    assert b"v1.1" in response.data


def test_update_student_updates_database(app, client):
    """POST /students/<id>/edit updates the existing student record in the database."""
    with app.app_context():
        student = _seed_student()
        student_id = student.id

    response = client.post(
        f"/students/{student_id}/edit",
        data={
            "name": "Ali Raza Khan",
            "roll_number": "CS-101",
            "email": "ali.raza@example.com",
            "department": "Data Science",
            "semester": "6",
        },
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"Ali Raza Khan" in response.data
    assert b"Data Science" in response.data

    with app.app_context():
        assert Student.query.count() == 1
        updated = db.session.get(Student, student_id)
        assert updated is not None
        assert updated.name == "Ali Raza Khan"
        assert updated.email == "ali.raza@example.com"
        assert updated.department == "Data Science"
        assert updated.semester == 6


def test_delete_student_post_only_and_removes_from_database(app, client):
    """Delete requires POST (GET returns 405) and removes the record from the database."""
    with app.app_context():
        student = _seed_student()
        student_id = student.id

    get_response = client.get(f"/students/{student_id}/delete")
    assert get_response.status_code == 405

    with app.app_context():
        assert db.session.get(Student, student_id) is not None

    post_response = client.post(
        f"/students/{student_id}/delete",
        follow_redirects=True,
    )
    assert post_response.status_code == 200
    assert b"deleted successfully" in post_response.data

    with app.app_context():
        assert db.session.get(Student, student_id) is None
        assert Student.query.count() == 0


def test_duplicate_roll_number_rejected_on_add_and_edit(app, client):
    """Duplicate roll numbers are rejected with 400 and leave database state intact."""
    with app.app_context():
        first = _seed_student(name="Ali Khan", roll_number="CS-101", email="ali@example.com")
        second = _seed_student(name="Bilal Tariq", roll_number="CS-102", email="bilal@example.com")
        second_id = second.id
        first_id = first.id

    add_resp = client.post(
        "/students/add",
        data={
            "name": "Duplicate Student",
            "roll_number": "CS-101",
            "email": "dup@example.com",
            "department": "Computer Science",
            "semester": "2",
        },
    )
    assert add_resp.status_code == 400
    assert b"already exists" in add_resp.data

    with app.app_context():
        assert Student.query.count() == 2
        assert db.session.get(Student, first_id).name == "Ali Khan"

    edit_resp = client.post(
        f"/students/{second_id}/edit",
        data={
            "name": "Bilal Tariq",
            "roll_number": "CS-101",
            "email": "bilal@example.com",
            "department": "Computer Science",
            "semester": "4",
        },
    )
    assert edit_resp.status_code == 400
    assert b"already exists" in edit_resp.data

    with app.app_context():
        unchanged = db.session.get(Student, second_id)
        assert unchanged.roll_number == "CS-102"


@pytest.mark.parametrize("empty_field", ["name", "roll_number", "email", "department", "semester"])
def test_empty_fields_rejected_without_database_write(app, client, empty_field):
    """Missing or whitespace-only fields return 400 and do not insert a record."""
    payload = {
        "name": "Zainab Malik",
        "roll_number": "EE-301",
        "email": "zainab@example.com",
        "department": "Electrical Engineering",
        "semester": "5",
    }
    payload[empty_field] = "   "

    response = client.post("/students/add", data=payload)

    assert response.status_code == 400
    assert b"All fields" in response.data

    with app.app_context():
        assert Student.query.count() == 0
