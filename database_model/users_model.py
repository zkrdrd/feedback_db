from sqlalchemy import ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Users(DeclarativeBase):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True)
    password: Mapped[str] = mapped_column()

    # Внешний ключ на account_page.id
    # id: Mapped[int] = mapped_column(ForeignKey("account_page.id"))

    # Связь обратно к пользователю
    # author: Mapped["account_page"] = relationship(back_populates="posts")
