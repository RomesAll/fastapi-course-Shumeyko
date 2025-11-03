from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from fastapi import FastAPI, Depends
from typing import Annotated
import uvicorn

class Base(DeclarativeBase):
    pass

async def get_session():
    async with session_maker() as session:
        yield session

app = FastAPI()
engine = create_async_engine("sqlite+aiosqlite:///data.db")
session_maker = async_sessionmaker(engine, expire_on_commit=False)
SessionDep = Annotated[AsyncSession, Depends(get_session)]

class BooksORM(Base):
    __tablename__ = 'books'
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    author: Mapped[str]

@app.post('/setup-db')
async def setup_database():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)

@app.post('/books/create')
async def create_books(title: str, author: str, session: SessionDep):
    new_book = BooksORM(title=title, author=author)
    session.add(new_book)
    await session.commit()
    return {'message': 'ok'}

if __name__ == '__main__':
    uvicorn.run("main:app", reload=True)