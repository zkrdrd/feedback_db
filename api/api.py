from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import Depends, FastAPI
from sqlalchemy.ext.asyncio import AsyncSession

from psql.connection.engine import Engine
from psql.repository.user_repository import UserRepository


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Старт
    engine = Engine.create_db_engine(
        Path(__file__).resolve().parent / ".." / "helpers" / "database_connection.json"
    )
    session_factory = Engine.create_session_factory(engine)
    app.state.engine = engine
    app.state.session_factory = session_factory
    yield
    # Остановка
    await engine.dispose()


app = FastAPI(lifespan=lifespan)

# async def get_session() -> AsyncSession:
#     # Берём фабрику из app.state
#     session_factory = app.state.session_factory
#     async with session_factory() as session:
#         yield session


# def get_user_repo(session: AsyncSession = Depends(get_session)) -> UserRepository:
#     return UserRepository(session)


@app.post("/element")
async def set_data(data: dict):
    return await UserRepository.set_data(data)


@app.post("/element/update/{name}")
async def update_by_name(name: str, data: dict):
    return await UserRepository.update_by_name(name, data)


@app.get("/element/{name}")
async def get_by_name(name: str):
    return await UserRepository.get_by_name(name)


@app.post("/element/delete/{name}")
async def delete_by_name(name: str):
    return await UserRepository.delete_by_name(name)
