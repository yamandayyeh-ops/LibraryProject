from repos.user_repo import user_repo 
from sqlalchemy.orm import Session
from fastapi import HTTPException

class UserService: # Changed to PascalCase for clarity
    def __init__(self, db: Session):
        # Properly initialize the repository
        self.db = db
        self.user_repo = user_repo(db)

    def create_user(self, user_data): # Removed strict type hint to allow dict or schema
        """
        Handles user creation/syncing from both Routes and Kafka Events.
        """
        # 1. Check if the incoming data is a Schema object (from Route) or a Dict (from Kafka)
        if hasattr(user_data, "dict"):
            # Convert Schema to dictionary for the Repository
            data = user_data.dict()
        else:
            # It is already a dictionary from Kafka
            data = user_data

        # 2. Call the Repository sync method
        # This handles the "if not existing_user" logic implemented in the repo
        new_user = self.user_repo.sync_user(data)
        
        return new_user