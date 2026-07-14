"""
app.py
------
Main entry point for the Lab 3 inventory demo application.
Reads from inventory.py, calculates total stock value using helpers.
"""

from inventory import inventory, add_item
from utils.helpers import highest_stock_item, lowest_stock_item, total_stock_value


def print_report(data):
    print("Current Inventory:")
    for item in data:
        print(f"  {item['item_name']:<10} qty:{item['quantity']:>4}  price:${item['price']:>7.2f}")

    top = highest_stock_item(data)
    bottom = lowest_stock_item(data)
    total = total_stock_value(data)

    print(f"\nHighest stock item : {top['item_name']} ({top['quantity']})" if top else "N/A")
    print(f"Lowest stock item  : {bottom['item_name']} ({bottom['quantity']})" if bottom else "N/A")
    print(f"Total stock value  : ${total:.2f}")


def main():
    add_item("Monitor", 12, 120.00)
    print_report(inventory)


if __name__ == "__main__":
    main()