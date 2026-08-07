from psql.repository.base_repository import BaseRepository


class UserRepository(BaseRepository):
    @classmethod
    async def update_by_name(cls, name: str, data: dict) -> None:
        pass

    @classmethod
    async def set_data(cls, data: dict) -> None:
        pass

    @classmethod
    async def get_by_name(cls, name: str) -> dict:
        return {"hello": "world"}

    @classmethod
    async def delete_by_name(cls, name: str) -> None:
        pass
