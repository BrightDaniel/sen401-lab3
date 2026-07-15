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
    # Adaptive maintenance: replaced manual validation with Pydantic
    # model (InventoryItem), and updated type hints for Python 3.12.
    validated = InventoryItem(item_name=item_name, quantity=quantity, price=price)
    inventory.append({
        "item_name": validated.item_name,
        "quantity": validated.quantity,
        "price": validated.price,
    })