import app.schemas as schema
from fastapi import FastAPI, status, HTTPException, Depends
from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from app.database import get_db
from app.models import User
import app.security as sec


app = FastAPI()




@app.post("/auth/register", response_model=schema.UserPublic, status_code=status.HTTP_201_CREATED)
def create_user(payload:schema.UserCreate, db: Session=Depends(get_db)):
    query = select(User).where(User.email == payload.email)
    if db.execute(query).scalar_one_or_none():
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already registered")
    
    hashed_pass = sec.hashpassword(payload.password)
    new_user = User(email=payload.email, hashed_password=hashed_pass)
    
    db.add(new_user)
    try:
        db.commit()
        db.refresh(new_user)  
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already registered")
    
    return new_user
        

@app.post("/auth/login")
def login(payload: schema.UserLogin, db: Session=Depends(get_db)):
    user = db.execute(User,payload.email)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Email or Password is not correct")
    
    is_valid = sec.verify_password(payload.password, )