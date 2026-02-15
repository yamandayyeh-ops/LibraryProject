from fastapi import FastAPI
from database import engine, Base
from routers import books_routers
import asyncio
from consumer import consume_user_events  # Import your consumer
# 1. Create the database tables
# This looks at your models and creates them in Postgres if they don't exist
Base.metadata.create_all(bind=engine) 

app = FastAPI(
    title="Buser Library API",
    description="A DDD-structured FastAPI application",
    version="1.0.0"
)
@app.on_event("startup")
async def startup_event():
    # This line is the "engine" that listens for Kafka messages in the background
    asyncio.create_task(consume_user_events())
# 2. Register the Routers
# This connects your /books and /users endpoints to the app
app.include_router(books_routers.router)

@app.get("/")
def health_check():
    return {"status": "online", "message": "Buser API is running"}