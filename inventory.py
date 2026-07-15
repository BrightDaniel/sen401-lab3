"""
inventory.py
------------
Inventory data module for SEN 401 Lab 3 (Status Accounting & Auditing).
"""

inventory = [
    {"item_name": "Laptop", "quantity": 10, "price": 450.00},
    {"item_name": "Mouse", "quantity": 50, "price": 8.50},
    {"item_name": "Keyboard", "quantity": 30, "price": 15.00},
]


def add_item(item_name, quantity, price):
    # Corrective maintenance: validate input before adding.
    # Previously accepted any value, allowing invalid stock data
    # (negative quantity/price, empty names) to corrupt the inventory.
    if not item_name or not isinstance(item_name, str):
        raise ValueError("Item name must be a non-empty string.")
    if not isinstance(quantity, int) or quantity < 0:
        raise ValueError("Quantity must be a non-negative integer.")
    if not isinstance(price, (int, float)) or price < 0:
        raise ValueError("Price must be a non-negative number.")
    inventory.append({"item_name": item_name, "quantity": quantity, "price": price})