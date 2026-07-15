"""
inventory.py
------------
Inventory data module for SEN 401 Lab 3 (Status Accounting & Auditing).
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
    validated = InventoryItem(item_name=item_name, quantity=quantity, price=price)
    inventory.append({
        "item_name": validated.item_name,
        "quantity": validated.quantity,
        "price": validated.price,
    })


def average_price(data: list[dict]) -> float:
    # Perfective maintenance: added statistic beyond total stock value.
    if not data:
        return 0
    total = sum(item["price"] for item in data)
    return total / len(data)


def print_summary(data: list[dict]) -> None:
    # Perfective maintenance: clearer, aligned console output.
    print("Inventory Summary:")
    for item in data:
        print(f"  {item['item_name']:<10} qty:{item['quantity']:>4}  price:${item['price']:>7.2f}")
    print(f"\nAverage Price: ${average_price(data):.2f}")