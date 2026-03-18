from fastapi import FastAPI
from fastapi_pagination import add_pagination

from app.routers.genre import router as genre_router
from app.routers.saved import router as saved_router
from app.routers.books import router as books_router


app = FastAPI(title='library' , docs_url='/')


app.include_router(genre_router)
app.include_router(saved_router)
app.include_router(books_router)

add_pagination(app)