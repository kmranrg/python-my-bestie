"""Supermarket Profit Finder: read sales records, report profits."""
import csv
import re
from pathlib import Path

RECORDS_FILE = Path("records.txt")
REPORT_FILE = Path("profit.csv")
RECORD = (r"Product:\s*(.+)\n"
          r"QuantitySold:\s*(\d+)\n"
          r"CP:\s*(\d+)\n"
          r"SP:\s*(\d+)")


def read_records(path: Path) -> list[dict]:
    """Return one dictionary per product found in the file."""
    text = path.read_text(encoding="utf-8")
    products = []
    for name, qty, cp, sp in re.findall(RECORD, text):
        products.append({
            "product": name.strip(),
            "quantity": int(qty),
            "cp": int(cp),
            "sp": int(sp),
            "profit": (int(sp) - int(cp)) * int(qty),
        })
    return products


def print_report(products: list[dict]) -> None:
    print("*" * 14, "SUPERMARKET", "*" * 14)
    print(f"{'Product':<14}{'Qty':>5}{'CP':>6}{'SP':>6}{'Profit':>10}")
    print("-" * 41)
    for p in products:
        print(f"{p['product']:<14}{p['quantity']:>5}{p['cp']:>6}"
              f"{p['sp']:>6}{p['profit']:>10}")
    print("-" * 41)

    total = sum(p["profit"] for p in products)
    best = max(products, key=lambda p: p["profit"])
    print(f"{'Total profit':<31}{total:>10}")
    print(f"Most profitable: {best['product']} (₹{best['profit']})")


def save_csv(products: list[dict], path: Path) -> None:
    fields = ["product", "quantity", "cp", "sp", "profit"]
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(products)


def main() -> None:
    products = read_records(RECORDS_FILE)
    if not products:
        print(f"No records found in {RECORDS_FILE}.")
        return
    print_report(products)
    save_csv(products, REPORT_FILE)
    print(f"\nCSV file {REPORT_FILE} created.")


if __name__ == "__main__":
    main()
