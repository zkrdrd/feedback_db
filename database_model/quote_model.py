from sqlalchemy import ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

from database_model.base_model import BaseModel


class Quote(BaseModel):
    __tablename__ = "quote"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column()
    composition_id: Mapped[int] = mapped_column()
    quote: Mapped[str] = mapped_column()
