"""Fruit Store: manage a fruit shop's stock and print bills."""
import json
import time
from pathlib import Path

DATA_FILE = Path("fruits.json")


def load_fruits() -> dict:
    """Return the saved fruits, or an empty store the first time."""
    try:
        with open(DATA_FILE, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}


def save_fruits(fruits: dict) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(fruits, file, indent=2)


def ask_number(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a number.")


def add_fruit(fruits: dict) -> None:
    fruit_id = input("Fruit ID: ").strip().upper()
    if fruit_id in fruits:
        print(f"{fruit_id} is already in the store.")
        return
    name = input("Fruit name: ").strip().title()
    price = ask_number("Price (₹ per kg): ")
    fruits[fruit_id] = {"name": name, "price": price}
    save_fruits(fruits)
    print(f"{name} added to the store.")


def show_fruits(fruits: dict) -> None:
    if not fruits:
        print("There are no fruits in the store yet.")
        return
    print(f"\n{'ID':<6}{'Fruit':<12}{'Price (₹/kg)':>14}")
    for fruit_id, fruit in fruits.items():
        name, price = fruit["name"], fruit["price"]
        print(f"{fruit_id:<6}{name:<12}{price:>14.2f}")


def buy_fruits(fruits: dict) -> list:
    """Ask for fruit IDs and quantities; return the cart."""
    cart = []
    while True:
        fruit_id = input("Fruit ID (Enter to finish): ").strip().upper()
        if not fruit_id:
            return cart
        if fruit_id not in fruits:
            print("No fruit with that ID.")
            continue
        kg = ask_number("Quantity (kg): ")
        fruit = fruits[fruit_id]
        cart.append({"name": fruit["name"], "kg": kg,
                     "price": fruit["price"]})


def print_bill(cart: list) -> None:
    if not cart:
        print("The cart is empty. Buy some fruits first!")
        return

    print("\nCalculating bill", end="")
    for _ in range(5):
        time.sleep(0.3)
        print(".", end="", flush=True)
    print()

    print("\n" + "-" * 42)
    print(f"{'Fruit':<12}{'Kg':>6}{'₹/kg':>10}{'Amount':>14}")
    print("-" * 42)
    total = 0
    for item in cart:
        name, kg, price = item["name"], item["kg"], item["price"]
        amount = kg * price
        total += amount
        print(f"{name:<12}{kg:>6g}{price:>10.2f}{amount:>14.2f}")
    print("-" * 42)
    print(f"{'Total':<28}{total:>14.2f}")
    print("-" * 42)


def main() -> None:
    fruits = load_fruits()
    cart = []
    print("*** Fruit Store Management System ***")

    while True:
        print("\n1. Add fruit  2. Show fruits  3. Buy fruits")
        print("4. Print bill  5. Exit")
        match input("Enter choice: ").strip():
            case "1":
                add_fruit(fruits)
            case "2":
                show_fruits(fruits)
            case "3":
                cart = buy_fruits(fruits)
            case "4":
                print_bill(cart)
            case "5":
                print("Shop closed. Goodbye!")
                break
            case _:
                print("Invalid choice.")


if __name__ == "__main__":
    main()
