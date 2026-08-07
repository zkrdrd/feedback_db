from abc import ABC, abstractmethod
from pathlib import Path

from sqlalchemy.ext.asyncio import AsyncSession


class BaseRepository(ABC):
    def __init__(self, session: AsyncSession):
        self.session = session

    @classmethod
    @abstractmethod
    async def update_by_name(cls, name: str, data: dict) -> None: ...

    @classmethod
    @abstractmethod
    async def set_data(cls, data: dict) -> None: ...

    @classmethod
    @abstractmethod
    async def get_by_name(cls, name: str) -> dict: ...

    @classmethod
    @abstractmethod
    async def delete_by_name(cls, name: str) -> None: ...

    @classmethod
    @abstractmethod
    async def find_by_name(cls, name: str) -> None: ...
