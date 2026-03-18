from fastapi import APIRouter, Depends, HTTPException
from fastapi_pagination.ext.sqlalchemy import paginate
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from starlette import status

from app.databases.connection import get_db
from app.models.books import Book
from app.models.genre import Genre
from app.schemes.books import CreateBook, UpdateBook, ResponseBook

router = APIRouter(tags=['Books'], prefix='/books')
from fastapi_pagination import Page



@router.get('/', response_model=Page[ResponseBook])
def get_book(book: str=None,db= Depends(get_db)):
    if book:
        query = ((select(Book)).options(selectinload(Book.genre)).
                 where(Book.title.like(f"%{Book}%")))
    else:
        query = select(Book).options(selectinload(Book.genre))

    return paginate(db,query)

@router.post('/')
def create_book(data: CreateBook, db=Depends(get_db)):
    genre = db.get(Genre, data.genre_id)
    if not genre:
        raise HTTPException(404, 'enre not faund')
    obj= Book(
        title=data.title,
        author=data.author,
        file=data.file,
        image=data.image,
        genre_id=data.genre_id

    )
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj



@router.put('/',status_code=status.HTTP_201_CREATED)
def update_book(book_id : int,data: CreateBook, db=Depends(get_db)):
    book=db.get(Book , book_id)
    if not book:
        raise HTTPException(404, 'book not faund')
    book.genre_id=data.genre_id
    book.title=data.title
    book.author=data.author
    book.file=data.file
    book.image=data.image
    db.commit()
    db.refresh(book)
    return book




@router.delete('/{book_id}')
def delete_book(book_id: int, db=Depends(get_db)):
    book=db.get(Genre, book_id)
    if not book:
        raise HTTPException(404,'genre not faund')
    db.delete(book)
    db.commit()