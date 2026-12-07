import pytest, dotenv, os
dotenv.load_dotenv()
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient
from app.database import Base, get_db
from app.main import app


URL = os.getenv("DATABASE_URL_TEST")
if not URL:
    raise RuntimeError("Database url missing")


engine = create_engine(URL)

TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

def overide_db_get():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        
@pytest.fixture
def client():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    app.dependency_overrides[get_db] = overide_db_get
    
    yield TestClient(app)
    
    app.dependency_overrides.clear()

