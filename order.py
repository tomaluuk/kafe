from dataclasses import dataclass
from coffee import Coffee
from enum import StrEnum
import json

order_numbers_gen = iter(range(1, 1000))  # Example range for order numbers

@dataclass
class Order:
    coffee_str: str
    customer_name: str
    status: StrEnum["CREATED", "IN_PROGRESS", "COMPLETED"] = "CREATED"

    def __post_init__(self):
        self.coffee: Coffee = Coffee.from_str(self.coffee_str)
        self.order_number: int = next(order_numbers_gen)
        
        #TODO: store orders in an in-memory db
        print(f"Created order {self.coffee.name} for {self.customer_name}")

    def prepare_order(self):
        self.status = "IN_PROGRESS"

    def complete_order(self):
        print(f"Completing order number {self.order_number}")
        self.status = "COMPLETED"

    def check_status(self):
        return self.status

    @classmethod
    def from_json(cls, order_msg: str) -> "Order":
        order_dict = json.loads(order_msg, )
        print(f"Constructing order from payload.")
        
        return cls(**order_dict)
