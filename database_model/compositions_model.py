from sqlalchemy import ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

from database_model.base_model import BaseModel


class Compositions(BaseModel):
    __tablename__ = "composition"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[int] = mapped_column(unique=True)
    Raitings_id: Mapped[int] = mapped_column(ForeignKey("Raitingss.id"), unique=True)
    quote_id: Mapped[int] = mapped_column(ForeignKey("quote.id"), unique=True)
    feedback_id: Mapped[int] = mapped_column(ForeignKey("feedback.id"), unique=True)
    group_id: Mapped[int] = mapped_column(ForeignKey("group.id"), unique=True)
