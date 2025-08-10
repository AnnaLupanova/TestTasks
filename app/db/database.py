from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine, AsyncSession
from sqlalchemy.orm import Mapped, mapped_column, DeclarativeBase
from app.settings import settings


class Database:
    def __init__(self, url: str) -> None:
        self.engine = create_async_engine(url, echo=True)
        self.session_factory = async_sessionmaker(
            bind=self.engine, autoflush=False, autocommit=False, expire_on_commit=False
        )

    async def get_session(self) -> AsyncSession:
        async with self.session_factory() as session:
            yield session
            await session.close()


class Base(DeclarativeBase):
    id: Mapped[int] = mapped_column(primary_key=True, unique=True)


db = Database(settings.database_url)
