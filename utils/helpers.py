"""Find the value of the stock."""

from decimal import Decimal


def total_stock_value(items):
    """Use Decimal so money sums do not lose small amounts."""
    return sum((Decimal(str(item["price"])) * item["quantity"]
                for item in items), Decimal("0"))
