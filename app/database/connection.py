from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from config.settings import (
    DB_HOST,
    DB_NAME,
    DB_USER,
    DB_PASSWORD
)

DATABASE_URL = (
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}/{DB_NAME}"
)

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

SessionLocal = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=engine
)


def get_db():

    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()