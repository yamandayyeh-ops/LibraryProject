from uuid import UUID
from repos.books_repo import BooksRepo
from repos.user_repo import user_repo
from sqlalchemy.orm import Session
from fastapi import HTTPException
from schemas import BookCreate, BookRead
from datetime import datetime

class BooksService:
    def __init__(self, db: Session):
        # Initialize the repository with the database session
        self.books_repo = BooksRepo(db)
        self.user_repo = user_repo(db)
    def post_book(self, book_data:BookCreate):
        created = self.books_repo.post_book(book_data, self.books_repo.db) 
        return created
    
    def update(self, book_id: int, update_data: dict):
        updated_book = self.books_repo.update(book_id, update_data)
        if not updated_book:
            raise HTTPException(status_code=404, detail="Book not found")
        return updated_book
    def get_user_who_borrowed_book(self, book_id: int):
         book = self.books_repo.get_by_id(book_id)
         if not book:
            raise HTTPException(status_code=404, detail="Book not found")
         if not book.is_borrowed:
            raise HTTPException(status_code=400, detail="This book is not currently borrowed")
            
    
         return {"user_id": book.borrowed_by}
    
    def get_book(self, book_id: int):
        book = self.books_repo.get_by_id(book_id)
        if not book:
            raise HTTPException(status_code=404, detail="Book not found")
        return book

   # Add 'async' here
    async def borrow_book(self, book_id: int, user_id: UUID):  
        book = self.books_repo.get_by_id(book_id)
        if not book:
            raise HTTPException(status_code=404, detail="Book not found")
        if book.is_borrowed:
            raise HTTPException(status_code=400, detail="Book is already borrowed")
        
        user = self.user_repo.get_by_id(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        
        update_data = {
            "is_borrowed": True,
            "borrowed_by": user_id,
            "borrowed_date": datetime.utcnow()
        }
        
        updated_book = self.books_repo.update(book_id, update_data)
        return updated_book

    def return_book(self, book_id: int):
        book = self.books_repo.get_by_id(book_id)
        if not book:
            raise HTTPException(status_code=404, detail="Book not found")
        if not book.is_borrowed:
            raise HTTPException(status_code=400, detail="Book is not currently borrowed")
        
        update_data = {
            "is_borrowed": False,
            "borrowed_by": None,
            "borrowed_date": None
        }
        
        updated_book = self.books_repo.update(book_id, update_data)
        return updated_book