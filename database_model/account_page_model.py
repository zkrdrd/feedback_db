from sqlalchemy import ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

from database_model.base_model import BaseModel


class AccountPage(DeclarativeBase):
    __tablename__ = "account_page"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(unique=True)
    watch_id: Mapped[int] = mapped_column()
    Raitings_id: Mapped[int] = mapped_column()
    qoute_id: Mapped[int] = mapped_column()
    feedback_id: Mapped[int] = mapped_column()
