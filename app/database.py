from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
import os, dotenv

dotenv.load_dotenv()

URL = os.getenv("DATABASE_URL")
if not URL:
    raise RuntimeError("Database Url missing")
engine = create_engine(URL)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

class Base(DeclarativeBase):
    pass

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()