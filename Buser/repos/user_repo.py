from models.user import User
from sqlalchemy.orm import Session
from uuid import UUID


class user_repo:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, user_id: UUID):
        return self.db.query(User).filter(User.user_id == user_id).first()

    def sync_user(self, user_data: dict):
        """
        Sync an incoming user dictionary into the DB. Uses the repository's session.
        """
        incoming_id = user_data.get("id")

        existing_user = self.db.query(User).filter(User.user_id == incoming_id).first()
        if not existing_user:
            new_user = User(
                user_id=incoming_id,
                name=user_data.get("name"),
                email=user_data.get("email")
            )
            self.db.add(new_user)
            self.db.commit()
            self.db.refresh(new_user)
            return new_user

        return existing_user
