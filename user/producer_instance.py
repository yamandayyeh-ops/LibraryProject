from producer import KafkaProducerService

# Single shared producer instance used by the app (started/stopped in main)
producer_service = KafkaProducerService()
