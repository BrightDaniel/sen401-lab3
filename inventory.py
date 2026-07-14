"""
inventory.py
------------
Inventory data module for SEN 401 Lab 3 (Status Accounting & Auditing).

Holds a list of inventory items, each with item_name, quantity, and price.
"""

inventory = [
    {"item_name": "Laptop", "quantity": 10, "price": 450.00},
    {"item_name": "Mouse", "quantity": 50, "price": 8.50},
    {"item_name": "Keyboard", "quantity": 30, "price": 15.00},
]


def add_item(item_name, quantity, price):
    inventory.append({"item_name": item_name, "quantity": quantity, "price": price})