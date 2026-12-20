"""Student data: checking it and storing it in SQLite."""
import sqlite3
from dataclasses import dataclass

SUBJECTS = ("maths", "science", "english")


@dataclass
class Student:
    roll_no: int
    name: str
    maths: int
    science: int
    english: int

    def total(self) -> int:
        return self.maths + self.science + self.english

    def percentage(self) -> float:
        return round(self.total() / (100 * len(SUBJECTS)) * 100, 2)


def make_student(roll_no: str, name: str,
                 marks: list[str]) -> Student:
    """Check the typed values and build a Student.

    Raises ValueError with a message for the user if anything is
    wrong.
    """
    roll_no, name = roll_no.strip(), name.strip()
    if not roll_no.isdecimal():
        raise ValueError("The roll number must be a whole number.")
    if not name or not name.replace(" ", "").isalpha():
        raise ValueError("The name may contain only letters.")
    checked = []
    for subject, mark in zip(SUBJECTS, marks):
        mark = mark.strip()
        if not mark.isdecimal() or int(mark) > 100:
            raise ValueError(f"{subject.capitalize()} marks must be "
                             "a whole number from 0 to 100.")
        checked.append(int(mark))
    return Student(int(roll_no), name.title(), *checked)


def connect(path: str = "students.db") -> sqlite3.Connection:
    """Open the database, creating the table the first time."""
    db = sqlite3.connect(path)
    db.execute("""
        CREATE TABLE IF NOT EXISTS students (
            roll_no INTEGER PRIMARY KEY,
            name    TEXT NOT NULL,
            maths   INTEGER,
            science INTEGER,
            english INTEGER
        )
    """)
    return db


def add_student(db: sqlite3.Connection, student: Student) -> None:
    try:
        with db:
            db.execute("INSERT INTO students VALUES (?, ?, ?, ?, ?)",
                       (student.roll_no, student.name, student.maths,
                        student.science, student.english))
    except sqlite3.IntegrityError:
        raise ValueError(f"Roll number {student.roll_no} "
                         "is already saved.") from None


def find_student(db: sqlite3.Connection,
                 roll_no: int) -> Student | None:
    row = db.execute("SELECT * FROM students WHERE roll_no = ?",
                     (roll_no,)).fetchone()
    return Student(*row) if row else None


def all_students(db: sqlite3.Connection) -> list[Student]:
    rows = db.execute("SELECT * FROM students ORDER BY roll_no")
    return [Student(*row) for row in rows]
