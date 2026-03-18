from pydantic import BaseModel


class ResponseBook(BaseModel):
    id:int
    title:str
    author: str
    image: str
    file: str
    genre_id: int


class CreateBook(BaseModel):
    title: str
    author: str
    file: str
    image: str
    genre_id: int


class UpdateBook(CreateBook):
    pass

