import json

from coffee import Coffee
from confluent_kafka import Consumer
from order import Order


class Barista: 

    def __init__(self):
        self._order_consumer = Consumer({
            'bootstrap.servers': 'localhost:9092',
            'group.id': 'mygroup',
            'auto.offset.reset': 'earliest'
        })

        self._order_consumer.subscribe(['customer_order'])

    def process_order(self, order_msg: str):
        order = Order.from_json(order_msg)
        #TODO: get order number from "database" and process
        print(f"Processing order: {order}")

    def receive_orders(self):

        while True:
            msg = self._order_consumer.poll(1.0)

            if msg is None:
                continue
            if msg.error():
                print("Consumer error: {}".format(msg.error()))
                continue
            else:
                order_msg = msg.value().decode("utf-8") 
                
                self.process_order(order_msg)


def main():
    barista = Barista()
    barista.receive_orders()

if __name__ == "__main__":
    main()
