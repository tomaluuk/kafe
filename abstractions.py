import asyncio
from confluent_kafka.aio import AIOProducer
from abc import ABC

class Producer(ABC):

    async def produce(self, topic: str, payload: str):
        self._producer = AIOProducer({
            'bootstrap.servers': 'localhost:9092'
        })
        try:
            # produce() returns a Future; first await the coroutine to get the Future,
            # then await the Future to get the delivered Message.
            delivery_future = await self._producer.produce(topic=topic, value=payload)
            delivered_msg = await delivery_future
            # Optionally flush any remaining buffered messages before shutdown
            await self._producer.flush()
        finally:
            await self._producer.close()

    def run(self, topic: str, payload: str):
        asyncio.run(self.produce(topic, payload))