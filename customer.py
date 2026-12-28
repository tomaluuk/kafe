from abstractions import Producer
import json

class Customer(Producer):
    
    def __init__(self, name: str):
        super().__init__()
        self.name = name
        self.interested_topics = ["customer_order", "completed_order"]

    def order_coffee(self, coffee_str: str) -> None:
        print(f"Customer {self.name} is ordering coffee: {coffee_str}")
        payload = {
            "customer_name": self.name,
            "coffee_str": coffee_str
        }
        self.run(
            topic="customer_order",
            payload=json.dumps(payload, sort_keys=True)
        )
    