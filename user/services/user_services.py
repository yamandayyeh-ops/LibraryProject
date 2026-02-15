from repo.user_repo import user_repo
from schemas import UserCreate
from sqlalchemy.orm import Session
from fastapi import HTTPException
from uuid import UUID


class UserService:
    def __init__(self, db: Session, producer_service=None):
        self.user_repo = user_repo(db)
        self.producer_service = producer_service

    def get_by_id(self, user_id: UUID):
        user = self.user_repo.get_by_id(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user

    def get_by_email(self, email: str):
        user = self.user_repo.get_by_email(email)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user

    async def create_user(self, user_data: UserCreate):
        new_user = self.user_repo.create_user(user_data.name, user_data.email)

        if self.producer_service:
            # Use the model's primary key attribute name `user_id` and serialize as string
            user_dict = {"id": str(new_user.user_id), "name": new_user.name, "email": new_user.email}
            await self.producer_service.send_user_created(user_dict)

        return new_user

    def get_all_users(self):
            return self.user_repo.get_all_users()