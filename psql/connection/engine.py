from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from psql.connection.prepare_connection import PrepareConnection


class Engine:

    DB_HOST = "localhost"
    DB_PORT = 5432
    DB_USER = "myuser"
    DB_PASSWORD = "mypassword"
    DB_NAME = "mydatabase"

    DATABASE_URL = (
        f"postgresql+asyncpg://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )

    @classmethod
    def create_db_engine(cls, file_path: str):
        """Создаёт движок с пулом соединений (вызывается один раз)."""
        PrepareConnection().parse_json(file_path)

        return create_async_engine(
            cls.DATABASE_URL,
            pool_size=10,
            max_overflow=20,
            pool_timeout=30,
            pool_recycle=1800,
            echo=False,
        )

    @classmethod
    def create_session_factory(cls, engine):
        """Создаёт фабрику сессий для переиспользования."""
        return async_sessionmaker(
            engine,
            class_=AsyncSession,
            expire_on_commit=False,
        )
