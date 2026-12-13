from app import db


class Student(db.Model):
    """Database model representing an enrolled student."""

    __tablename__ = "students"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    roll_number = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(120), nullable=False)
    department = db.Column(db.String(100), nullable=False)
    semester = db.Column(db.Integer, nullable=False)

    def __repr__(self) -> str:
        return f"<Student {self.roll_number} - {self.name}>"
