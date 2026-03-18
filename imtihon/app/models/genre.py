from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.databases.base import Base
from typing import List


class Genre(Base):
    __tablename__ = 'genre'

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str]

    book: Mapped[List['Book']] = relationship(back_populates='genre')