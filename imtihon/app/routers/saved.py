
from fastapi import APIRouter, Depends, HTTPException
from fastapi_pagination import Page
from fastapi_pagination.ext.sqlalchemy import paginate
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from starlette import status

from app.databases.connection import get_db
from app.models.saved import Saved
from app.schemes.saved import CreateSaved, UpdateSaved, ResponseSaved

router = APIRouter(tags=['Saved'], prefix='/saved')

@router.get('/',response_model=Page[ResponseSaved])
def get_saved(saved : str= None , db= Depends(get_db)):
    query = select(Saved).options(selectinload(Saved.book))
    return paginate(db, query)







@router.post('/')
def create_saved(data: CreateSaved, db=Depends(get_db)):
    obj= Saved(
        book_id=data.book_id,
        added_time=data.added_time

    )
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj




@router.delete('/{saved_id}')
def delete_saved(saved_id: int, db=Depends(get_db)):
    saved=db.get(Saved, saved_id)
    if not saved:
        return {'msg', 'saved not found'}
    else:
        db.delete(saved)
        db.commit()
        return {'message': 'Saved deleted...'}


@router.put('/',status_code=status.HTTP_201_CREATED)
def update_saved(saved_id : int,data: CreateSaved, db=Depends(get_db)):
    saved=db.get(Saved , saved_id)
    if not saved:
        raise HTTPException(404, 'genre not faund')
    saved.book_id=data.book_id
    saved.added_time=data.added_time
    db.commit()
    db.refresh(saved)
    return saved



@router.delete('/{saved_id}')
def delete_saved(saved_id: int, db=Depends(get_db)):
    saved=db.get(Saved, saved_id)
    if not saved:
        raise HTTPException(404,'saved not faund')
    db.delete(saved)
    db.commit()

