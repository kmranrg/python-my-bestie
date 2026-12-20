"""Employee Database: add, show, change and list employees."""

FIELDS = ["name", "age", "city", "phone", "salary"]


def ask_int(prompt: str) -> int:
    """Ask until the user types a whole number, then return it."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")


def ask_phone() -> str:
    """Ask until the user types a 10-digit phone number."""
    while True:
        phone = input("Phone (10 digits): ").strip()
        if phone.isdecimal() and len(phone) == 10:
            return phone
        print("A phone number has exactly 10 digits.")


def ask_field(field: str) -> str | int:
    """Ask for one field, checking numbers and phone numbers."""
    match field:
        case "age":
            return ask_int("Age: ")
        case "salary":
            return ask_int("Salary (₹ per month): ")
        case "phone":
            return ask_phone()
        case _:
            return input(f"{field.capitalize()}: ").strip()


def add_employee(staff: dict) -> None:
    emp_id = input("Employee ID: ").strip()
    if emp_id in staff:
        print("That ID is already used.")
        return

    employee = {}
    for field in FIELDS:
        employee[field] = ask_field(field)
    staff[emp_id] = employee
    print(f"Employee {emp_id} added.")


def show_employee(staff: dict) -> None:
    emp_id = input("Employee ID: ").strip()
    if emp_id not in staff:
        print("No employee with that ID.")
        return

    print(f"\n--- Employee {emp_id} ---")
    for field, value in staff[emp_id].items():
        print(f"{field.capitalize():<7}: {value}")


def change_employee(staff: dict) -> None:
    emp_id = input("Employee ID: ").strip()
    if emp_id not in staff:
        print("No employee with that ID.")
        return

    print("What do you want to change?")
    for number, field in enumerate(FIELDS, start=1):
        print(f"{number}. {field.capitalize()}")
    print(f"{len(FIELDS) + 1}. Nothing, back to the menu")

    choice = ask_int("Enter choice: ")
    if 1 <= choice <= len(FIELDS):
        field = FIELDS[choice - 1]
        staff[emp_id][field] = ask_field(field)
        print(f"{field.capitalize()} updated.")
    elif choice != len(FIELDS) + 1:
        print("Invalid choice.")


def list_employees(staff: dict) -> None:
    if not staff:
        print("No employees yet.")
        return

    print(f"\n{'ID':<5}{'Name':<15}{'City':<10}{'Salary (₹)':>12}")
    for emp_id, emp in staff.items():
        print(f"{emp_id:<5}{emp['name']:<15}{emp['city']:<10}"
              f"{emp['salary']:>12,}")


def main() -> None:
    staff = {}
    while True:
        print("\n========== Employee Database ==========")
        print("1. Add  2. Show  3. Change  4. List  5. Exit")

        match input("Enter choice: ").strip():
            case "1":
                add_employee(staff)
            case "2":
                show_employee(staff)
            case "3":
                change_employee(staff)
            case "4":
                list_employees(staff)
            case "5":
                print("Goodbye!")
                break
            case _:
                print("Invalid choice.")


if __name__ == "__main__":
    main()
