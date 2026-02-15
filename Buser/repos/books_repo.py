from models.books import Book
from sqlalchemy.orm import Session
from schemas import BookCreate


class BooksRepo:
    def __init__(self, db: Session):

        self.db = db
    
    def get_by_id(self, book_id: int):
        return self.db.query(Book).filter(Book.book_id == book_id).first()
    def update(self, book_id: int , update_data: dict): 
        book = self.get_by_id(book_id)
        if not book:
            return None
        for key, value in update_data.items():
            setattr(book, key, value)
        self.db.commit()
        return book
    
    
    def get_all(self): 
        return self.db.query(Book).all() 
    
    
    def borrow_book(self, book_id: int):
        book = self.get_by_id(book_id)
        if not book:
            return None
        return book
    
    
     
    
    def post_book(self, book_data:BookCreate,db: Session ): 
        new_book = Book(**book_data.dict())
        db.add(new_book)
        db.commit()
        db.refresh(new_book)  # Refresh to get the new book's ID
        return new_book 
    
    
    def return_book(self, book_id: int):
        book = self.get_by_id(book_id)
        if not book:
            return None
        book.borrowed_by = None
        self.db.commit()
        return book
