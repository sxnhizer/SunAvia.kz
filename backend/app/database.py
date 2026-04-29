# backend/app/database.py
# ПОЛНОСТЬЮ ЗАМЕНИ НА ЭТО

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

for key in [
    "PGHOST",
    "PGPORT",
    "PGUSER",
    "PGPASSWORD",
    "PGDATABASE",
    "PGSERVICE",
    "PGSERVICEFILE",
    "PGPASSFILE",
]:
    os.environ.pop(key, None)

DATABASE_URL = "postgresql+psycopg://postgres:123456@127.0.0.1:5433/aviatickets"

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()