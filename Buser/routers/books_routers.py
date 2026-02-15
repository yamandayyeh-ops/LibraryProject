from uuid import UUID
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from services.books_services import BooksService
from schemas import BookCreate, BookRead
router = APIRouter(
    prefix="/books",
    tags=["books"]
)

@router.get("/{book_id}")
def get_book(book_id: int, db: Session = Depends(get_db)):
    service = BooksService(db)
    return service.get_book(book_id)
@router.get("/{book_id}/borrowed_bywho")
def book_borrowed_by_user(book_id: int, db: Session = Depends(get_db)):
    service = BooksService(db)    
    return service.get_user_who_borrowed_book(book_id)

@router.post("/{book_id}/borrow")
async def borrow_book(book_id: int, user_id: UUID, db: Session = Depends(get_db)):
    service = BooksService(db)
    return await service.borrow_book(book_id, user_id)


@router.post("/")
def create_book(book_data: BookCreate, db: Session = Depends(get_db)):
    service = BooksService(db)
    return service.post_book(book_data)
@router.put("/{book_id}/return")
def return_book(book_id: int, db: Session = Depends(get_db)):
    service = BooksService(db)
    return service.return_book(book_id)
