"""A small calculator with a tkinter window."""
import tkinter as tk


def calculate(first: str, second: str, operation: str) -> str:
    """Return the result of 'first operation second' as text."""
    try:
        a = float(first)
        b = float(second)
    except ValueError:
        return "Please enter two numbers."
    if operation == "+":
        result = a + b
    elif operation == "-":
        result = a - b
    elif operation == "×":
        result = a * b
    elif operation == "÷":
        if b == 0:
            return "You can't divide by zero."
        result = a / b
    else:
        return f"Unknown operation: {operation}"
    return f"{tidy(a)} {operation} {tidy(b)} = {tidy(result)}"


def tidy(number: float) -> str:
    """Show 7.0 as 7, and round long decimals."""
    if number.is_integer():
        return str(int(number))
    return str(round(number, 6))


def main() -> None:
    root = tk.Tk()
    root.title("Small Calculator")
    root.resizable(False, False)

    tk.Label(root, text="This is a small calculator") \
        .grid(row=0, column=0, columnspan=2, pady=5)

    first_entry = tk.Entry(root, width=14)
    first_entry.grid(row=1, column=0, padx=5, pady=5)
    second_entry = tk.Entry(root, width=14)
    second_entry.grid(row=1, column=1, padx=5, pady=5)

    result_label = tk.Label(root, text="Type two numbers")
    result_label.grid(row=4, column=0, columnspan=2, pady=8)

    def show(operation: str) -> None:
        text = calculate(first_entry.get(), second_entry.get(),
                         operation)
        result_label.config(text=text)

    tk.Button(root, text="Add", width=10,
              command=lambda: show("+")).grid(row=2, column=0)
    tk.Button(root, text="Subtract", width=10,
              command=lambda: show("-")).grid(row=2, column=1)
    tk.Button(root, text="Multiply", width=10,
              command=lambda: show("×")).grid(row=3, column=0)
    tk.Button(root, text="Divide", width=10,
              command=lambda: show("÷")).grid(row=3, column=1)

    root.mainloop()


if __name__ == "__main__":
    main()
