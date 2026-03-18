from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.databases.base import Base
from typing import List


class Book(Base):
    __tablename__ = 'books'

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    title: Mapped[str]
    author: Mapped[str]
    file: Mapped[str]
    image: Mapped[str]
    genre_id: Mapped[int] = mapped_column(ForeignKey('genre.id'))

    genre: Mapped['Genre'] = relationship(back_populates='book')
    saved: Mapped[List['Saved']] = relationship(back_populates='book')


