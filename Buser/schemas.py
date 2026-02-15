from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from uuid import UUID
from datetime import datetime


class BookCreate(BaseModel):
    title: str
    author: str
    data: Optional[str] = None
    number_of_copies: Optional[int] = 1
    class Config:
        orm_mode = True  # Enable ORM mode for compatibility with SQLAlchemy models


class BookRead(BaseModel):
    book_id: int
    title: str
    author: str
    data: Optional[str]
    number_of_copies: int
    is_borrowed: bool
    borrowed_date: Optional[datetime]
    borrowed_by: Optional[UUID]
    
        
