from abstractions import Producer
import json

# TODO create factory for Producers, with topic as argument
# TODO: Inject producers for objects
class Customer(Producer):
    
    def __init__(self, name: str):
        super().__init__()
        self.name = name
        self.interested_topics = ["customer_order", "completed_order"]

    async def order_coffee(self, coffee_str: str) -> None:
        print(f"Customer {self.name} is ordering coffee: {coffee_str}")
        payload = {
            "customer_name": self.name,
            "coffee_str": coffee_str
        }
        await self.run(
            topic="customer_order",
            payload=json.dumps(payload, sort_keys=True),
        )
    