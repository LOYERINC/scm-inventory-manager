"""Show the total stock value."""

from inventory import ITEMS


def total_stock_value(items):
    return sum(item["quantity"] + item["price"] for item in items)


if __name__ == "__main__":
    print("Total stock value:", total_stock_value(ITEMS))
