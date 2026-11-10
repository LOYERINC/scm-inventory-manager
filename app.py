"""Show the total stock value."""
from inventory import ITEMS
from utils.helpers import total_stock_value

if __name__ == "__main__":
    print("Total stock value:", total_stock_value(ITEMS))
