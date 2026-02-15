from fastapi import FastAPI
from database import engine, Base
from routes.user_routes import router
from producer_instance import producer_service

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.on_event("startup")
async def startup_event():
    await producer_service.start()


@app.on_event("shutdown")
async def shutdown_event():
    await producer_service.stop()



@app.get("/")
def health_check():
    return {"status": "User Service is running"}



app.include_router(router)