"""Student Report Mailer: the tkinter window."""
import os
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, simpledialog

import mailer
import reports
import students

REPORT_FILE = Path("report.csv")


def main() -> None:
    db = students.connect()

    root = tk.Tk()
    root.title("Student Report Mailer")
    root.resizable(False, False)

    labels = ["Roll number", "Name", "Maths", "Science", "English",
              "Email to"]
    entries = {}
    for row, text in enumerate(labels):
        tk.Label(root, text=text).grid(row=row, column=0, sticky="w",
                                       padx=8, pady=3)
        entry = tk.Entry(root, width=28)
        entry.grid(row=row, column=1, padx=8, pady=3)
        entries[text] = entry

    def add() -> None:
        try:
            student = students.make_student(
                entries["Roll number"].get(), entries["Name"].get(),
                [entries[s].get() for s in ("Maths", "Science",
                                            "English")])
            students.add_student(db, student)
        except ValueError as error:
            messagebox.showerror("Cannot add", str(error))
        else:
            messagebox.showinfo("Added", f"{student.name} saved.")

    def lookup() -> students.Student | None:
        roll_no = entries["Roll number"].get().strip()
        if not roll_no.isdecimal():
            messagebox.showerror("Roll number",
                                 "Type a roll number first.")
            return None
        student = students.find_student(db, int(roll_no))
        if student is None:
            messagebox.showerror("Not found",
                                 f"No student with roll {roll_no}.")
        return student

    def show_percentage() -> None:
        student = lookup()
        if student:
            messagebox.showinfo("Percentage",
                                reports.report_card(student))

    def save_report() -> None:
        all_students = students.all_students(db)
        reports.save_csv(all_students, REPORT_FILE)
        count = len(all_students)
        noun = "student" if count == 1 else "students"
        messagebox.showinfo("Report saved",
                            f"{count} {noun} saved to {REPORT_FILE}.")

    def email_report() -> None:
        student = lookup()
        if not student:
            return
        try:
            msg = mailer.build_email(
                entries["Email to"].get().strip(),
                f"Report card: {student.name}",
                reports.report_card(student))
        except ValueError as error:
            messagebox.showerror("Email address", str(error))
            return
        password = os.environ.get("EMAIL_APP_PASSWORD") or \
            simpledialog.askstring("App Password",
                                   "Gmail App Password:", show="*")
        if not password:
            return
        try:
            mailer.send_email(msg, password)
        except Exception as error:
            messagebox.showerror("Not sent", str(error))
        else:
            messagebox.showinfo("Sent", f"Sent to {msg['To']}.")

    buttons = [("Add student", add),
               ("Show percentage", show_percentage),
               ("Save CSV report", save_report),
               ("Email report card", email_report)]
    for i, (text, command) in enumerate(buttons):
        tk.Button(root, text=text, width=16, command=command).grid(
            row=len(labels) + i // 2, column=i % 2, padx=8, pady=4)

    root.mainloop()
    db.close()


if __name__ == "__main__":
    main()
