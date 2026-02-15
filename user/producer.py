import json
from aiokafka import AIOKafkaProducer
import os

class KafkaProducerService:
    def __init__(self):
        # Use internal Kafka address for Docker
        self.bootstrap_servers = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "kafka:9092")
        self.producer = None

    async def start(self):
        self.producer = AIOKafkaProducer(bootstrap_servers=self.bootstrap_servers)
        await self.producer.start()

    async def stop(self):
        if self.producer:
            await self.producer.stop()

    async def send_user_created(self, user_data: dict):
        # This sends the user info to the 'user_created' topic
        payload = json.dumps(user_data).encode('utf-8')
        await self.producer.send_and_wait("user_created", payload)