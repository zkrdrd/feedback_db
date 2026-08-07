from sqlalchemy import ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

from database_model.base_model import BaseModel


class Feedback(BaseModel):
    __tablename__ = "feedback"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column()
    composition_id: Mapped[int] = mapped_column()
    feedback: Mapped[str] = mapped_column()
