
from fastapi import APIRouter, Depends , HTTPException
from fastapi_pagination import Page
from fastapi_pagination.ext.sqlalchemy import paginate
from sqlalchemy import select
from typing import List

from starlette import status

from app.databases.connection import get_db
from app.models.genre import Genre
from app.schemes.genre import CreateGenre, UpdateGenre, ResponseGenre

router = APIRouter(tags=['Genre'], prefix='/genre')

@router.get('/',response_model=Page[ResponseGenre])
def get_book(name: str=None, db= Depends(get_db)):
    if name:
        query=select(Genre).where(Genre.name.like(f"%{name}%"))

    else:
        query=select(Genre)
    return paginate(db, query)


@router.post('/', status_code=status.HTTP_201_CREATED)
def create_genre(data: CreateGenre, db = Depends(get_db)):
    obj = Genre(
        name=data.name
    )
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@router.put('/',status_code=status.HTTP_201_CREATED)
def update_genre(genre_id : int,data: CreateGenre, db=Depends(get_db)):
    genre=db.get(Genre , genre_id)
    if not genre:
        raise HTTPException(404, 'genre not faund')
    genre.name=data.name
    db.commit()
    db.refresh(genre)
    return genre




@router.delete('/{genre_id}')
def delete_genre(genre_id: int, db=Depends(get_db)):
    genre=db.get(Genre, genre_id)
    if not genre:
        raise HTTPException(404,'genre not faund')
    db.delete(genre)
    db.commit()
