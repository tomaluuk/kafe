import asyncio

from admin import create_topics
from customer import Customer
from order import Order
    
def prepare_order(order: Order):
    order.prepare_order()
    order.coffee.prepare()

def complete_order(order: Order):
    order.complete_order()

def pick_up_completed_order(order: Order):
        print(f"{order.customer_name.capitalize()} picked_up order number: {order.order_number}")

def create_order(customer: Customer, coffee_str: str) -> Order:
    customer.order_coffee(coffee_str)
    return Order(coffee_str)

async def main():
    create_topics()
    # for order in orders:
    #     prepare_order(order)
    #     complete_order(order)
    #     pick_up_completed_order(order)
    customer1 = Customer("Kille")
    customer2 = Customer("Kalle")
    
    await asyncio.gather(
        customer1.order_coffee("flat_white"),
        customer2.order_coffee("flat_white")
    )

if __name__ == "__main__":
    asyncio.run(main())
