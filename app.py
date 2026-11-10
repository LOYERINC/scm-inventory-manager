"""Show the stock list and its total value."""
from inventory import ITEMS
from utils.helpers import total_stock_value


def main():
    print("Inventory Manager")
    print(f"{'Item':<15} {'Quantity':>8} {'Price':>10}")
    print("-" * 35)
    for item in ITEMS:
        print(f"{item['item_name']:<15} {item['quantity']:>8} {item['price']:>10.2f}")
    print("-" * 35)
    print(f"Total stock value: {total_stock_value(ITEMS):.2f}")


if __name__ == "__main__":
    main()
