"""Advanced Calculator: a menu-driven calculator (Chapter 18)."""
from advanced import powers
from basic import operations

MENU = """
------- Advanced Calculator -------
1. Addition         5. Square root
2. Subtraction      6. Square
3. Multiplication   7. Cube root
4. Division         8. Cube
9. Exit"""


def ask_number(prompt: str) -> float:
    return float(input(prompt))


def ask_two_numbers() -> tuple[float, float]:
    return ask_number("First number: "), ask_number("Second number: ")


def show(result: float) -> None:
    print(f"Result: {result:g}")


def main() -> None:
    while True:
        print(MENU)
        choice = input("Enter choice: ")

        match choice:
            case "1":
                a, b = ask_two_numbers()
                show(operations.add(a, b))
            case "2":
                a, b = ask_two_numbers()
                show(operations.subtract(a, b))
            case "3":
                a, b = ask_two_numbers()
                show(operations.multiply(a, b))
            case "4":
                a, b = ask_two_numbers()
                if b == 0:
                    print("Sorry, you can't divide by zero.")
                else:
                    show(operations.divide(a, b))
            case "5":
                x = ask_number("Number: ")
                if x < 0:
                    print("Negative numbers have no real square root.")
                else:
                    show(powers.square_root(x))
            case "6":
                show(powers.square(ask_number("Number: ")))
            case "7":
                show(powers.cube_root(ask_number("Number: ")))
            case "8":
                show(powers.cube(ask_number("Number: ")))
            case "9":
                print("Goodbye!")
                break
            case _:
                print("Invalid choice.")


if __name__ == "__main__":
    main()
