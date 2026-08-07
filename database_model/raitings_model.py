from sqlalchemy import Float, ForeignKey, Integer, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

from database_model import BaseModel, Compositions, Users


class Raitings(BaseModel):
    __tablename__ = "raitings"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("users.id"), nullable=False
    )
    composition_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("compositions.id"), nullable=False
    )
    raiting: Mapped[float] = mapped_column(Float)

    # Опционально: relationship для удобной навигации
    user: Mapped["Users"] = relationship(back_populates="raitings")
    composition: Mapped["Compositions"] = relationship(back_populates="raitings")
