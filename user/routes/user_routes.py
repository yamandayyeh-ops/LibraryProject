from schemas import UserCreate
from services.user_services import UserService
from database import get_db
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from uuid import UUID
from producer_instance import producer_service

router = APIRouter()


@router.get("/users")
def get_all_users(db: Session = Depends(get_db)):
    service = UserService(db)
    return service.get_all_users()


@router.get("/users/{user_id}")
def get_user_by_id(user_id: UUID, db: Session = Depends(get_db)):
    service = UserService(db)
    return service.get_by_id(user_id)


@router.post("/users")
async def create_user(user: UserCreate, db: Session = Depends(get_db)):
    # Pass the producer_service here!
    service = UserService(db, producer_service=producer_service)
    new_user = await service.create_user(user) # Note: ensure your service method is async
    return new_user

@router.get("/users/email/{email}")
def get_user_by_email(email: str, db: Session = Depends(get_db)):
    service = UserService(db)
    return service.get_by_email(email)