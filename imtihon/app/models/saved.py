from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.databases.base import Base


class Saved(Base):
    __tablename__ = 'saved'

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    book_id: Mapped[int] = mapped_column(ForeignKey('books.id'))
    added_time: Mapped[int]

    book: Mapped['Book'] = relationship(back_populates='saved')