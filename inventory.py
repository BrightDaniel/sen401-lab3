"""
inventory.py
------------
Inventory data module for SEN 401 Lab 3 (Status Accounting & Auditing).

This file has gone through four maintenance passes:
    - Corrective : fixed missing input validation in add_item()
    - Adaptive   : added Pydantic-based validation, Python 3.12 type hints
    - Perfective : added average_price() and formatted summary output
    - Preventive : refactored into clear functions with docstrings/comments
"""

from pydantic import BaseModel, NonNegativeInt, NonNegativeFloat, Field


class InventoryItem(BaseModel):
    """Schema used to validate inventory item data before adding it."""
    item_name: str = Field(min_length=1)
    quantity: NonNegativeInt
    price: NonNegativeFloat


inventory: list[dict] = [
    {"item_name": "Laptop", "quantity": 10, "price": 450.00},
    {"item_name": "Mouse", "quantity": 50, "price": 8.50},
    {"item_name": "Keyboard", "quantity": 30, "price": 15.00},
]


def add_item(item_name: str, quantity: int, price: float) -> None:
    """Validate and add a new inventory item using the InventoryItem schema."""
    validated = InventoryItem(item_name=item_name, quantity=quantity, price=price)
    inventory.append({
        "item_name": validated.item_name,
        "quantity": validated.quantity,
        "price": validated.price,
    })


def average_price(data: list[dict]) -> float:
    """Return the average item price, or 0 if the list is empty."""
    if not data:
        return 0
    total = sum(item["price"] for item in data)
    return total / len(data)


def print_summary(data: list[dict]) -> None:
    """Print a formatted inventory summary with average price."""
    print("Inventory Summary:")
    for item in data:
        print(f"  {item['item_name']:<10} qty:{item['quantity']:>4}  price:${item['price']:>7.2f}")
    print(f"\nAverage Price: ${average_price(data):.2f}")


if __name__ == "__main__":
    print_summary(inventory)