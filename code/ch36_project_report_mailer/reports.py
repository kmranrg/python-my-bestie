"""Report card text and the CSV report."""
import csv
from pathlib import Path

from students import SUBJECTS, Student


def report_card(student: Student) -> str:
    lines = [
        "REPORT CARD",
        f"Roll number: {student.roll_no}",
        f"Name:        {student.name}",
        "",
    ]
    for subject in SUBJECTS:
        mark = getattr(student, subject)
        lines.append(f"{subject.capitalize():<12} {mark:>3} / 100")
    lines.append(f"{'Total':<12} {student.total():>3} / 300")
    lines.append(f"{'Percentage':<12} {student.percentage()} %")
    return "\n".join(lines)


def save_csv(all_students: list[Student], path: Path) -> None:
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["roll_no", "name", *SUBJECTS, "percentage"])
        for s in all_students:
            writer.writerow([s.roll_no, s.name, s.maths, s.science,
                             s.english, s.percentage()])
