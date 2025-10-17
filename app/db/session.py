from collections.abc import Generator
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session


from app.core.config import settings


# Using a synchronous engine for simplicity. For async, switch to AsyncEngine and async Session.
engine = create_engine(
settings.DATABASE_URL,
echo=False,
future=True,
)


SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False, future=True)

def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()