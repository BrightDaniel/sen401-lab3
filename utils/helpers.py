"""
utils/helpers.py
-----------------
Helper functions for the inventory dataset.
"""


def highest_stock_item(data):
    if not data:
        return None
    return max(data, key=lambda item: item["quantity"])


def lowest_stock_item(data):
    if not data:
        return None
    return min(data, key=lambda item: item["quantity"])


def total_stock_value(data):
    if not data:
        return 0
    total = 0
    for item in data:
        total += item["quantity"] * item["price"]
    return total