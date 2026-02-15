import json
import asyncio
import os
from aiokafka import AIOKafkaConsumer
from database import SessionLocal
from services.user_services import UserService 

# Use 'kafka:9092' for internal Docker communication
BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "kafka:9092")

async def consume_user_events(): 
    print(f"DEBUG: Starting consumer connecting to {BOOTSTRAP_SERVERS}", flush=True)
    
    consumer = AIOKafkaConsumer(
        'user_created', 
        bootstrap_servers=BOOTSTRAP_SERVERS,
        group_id="buser_sync_group",
        auto_offset_reset='earliest',  # MISSING PIECE: Read missed messages
        retry_backoff_ms=500,
        request_timeout_ms=30000, 
        value_deserializer=lambda v: json.loads(v.decode('utf-8'))
    )
    
    # 1. Start the Consumer
    try:
        await consumer.start()
        print("DEBUG: Kafka Consumer started successfully!", flush=True)
    except Exception as e:
        print(f"DEBUG: Failed to start consumer: {e}", flush=True)
        return

    # 2. Main Consumption Loop
    try:
        async for msg in consumer:
            user_data = msg.value
            print(f"DEBUG: Received user sync event: {user_data}", flush=True)
            
            # Create a new DB session for this message
            db = SessionLocal()
            try:
                # Initialize the Service (Buser version)
                service = UserService(db)
                
                # Use executor because service.create_user is NOT async
                # This prevents blocking the Kafka heartbeat
                loop = asyncio.get_event_loop()
                await loop.run_in_executor(None, service.create_user, user_data)
                
                print(f"DEBUG: User {user_data.get('name')} synced successfully.", flush=True)
            except Exception as e:
                print(f"DEBUG: Error processing message: {e}", flush=True)
            finally:
                db.close()
    except Exception as e:
        print(f"DEBUG: Consumer loop crashed: {e}", flush=True)
    finally:
        # 3. Clean Shutdown
        await consumer.stop()
        print("DEBUG: Consumer stopped.", flush=True)