from sqlalchemy import ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

from psql.database_model.base_model import BaseModel


class WatchStatus(BaseModel):
    __tablename__ = "watch_status"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column()
    composition_id: Mapped[int] = mapped_column()
    status_id: Mapped[int] = mapped_column()
