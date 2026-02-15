from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from uuid import UUID


class UserRead(BaseModel):
    user_id: UUID
    name: str
    email: str

    class Config:
        orm_mode = True


class UserCreate(BaseModel):
    name: str = Field(..., example="John Doe")
    email: EmailStr = Field(..., example="john.doe@example.com")

    class Config:
        orm_mode = True