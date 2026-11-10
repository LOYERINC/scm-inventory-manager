"""Check stock data and find its value."""

from decimal import Decimal, InvalidOperation


def item_price(item):
    """Read a price as Decimal and check that it is zero or more."""
    try:
        price = Decimal(str(item["price"]))
    except (InvalidOperation, KeyError) as error:
        raise ValueError("Each price must be a number.") from error
    if not price.is_finite() or price < 0:
        raise ValueError("Each price must be zero or more.")
    return price


def check_items(items):
    """Check names, whole-number quantities, and prices."""
    for item in items:
        name = item.get("item_name")
        quantity = item.get("quantity")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Each item must have a name.")
        if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity < 0:
            raise ValueError("Each quantity must be a whole number, zero or more.")
        item_price(item)


def total_stock_value(items):
    """Find quantity times price for each item, then add the values."""
    check_items(items)
    # Decimal keeps money sums exact. An empty stock list has value zero.
    return sum((item_price(item) * item["quantity"] for item in items), Decimal("0"))
