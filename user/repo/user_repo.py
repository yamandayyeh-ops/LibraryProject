from models.user import User
from sqlalchemy.orm import Session
from uuid import UUID
from fastapi import HTTPException


class user_repo:
    def __init__(self, db: Session):
        self.db = db

    def get_all_users(self):
        return self.db.query(User).all()

    def get_by_id(self, user_id: UUID):
        return self.db.query(User).filter(User.user_id == user_id).first()

    def get_by_email(self, email: str):
        return self.db.query(User).filter(User.email == email).first()

    def create_user(self, name: str, email: str):
        # Prevent duplicate emails; raise a meaningful HTTP error instead of letting DB raise
        if self.get_by_email(email):
            raise HTTPException(status_code=409, detail="Email already registered")

        new_user = User(name=name, email=email)
        self.db.add(new_user)
        self.db.commit()
        self.db.refresh(new_user)
        return new_user