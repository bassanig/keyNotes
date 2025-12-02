from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models.user_model import UserModel
from schemas.user_schema import User, UserCreate

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/users", response_model=list[User])
def get_users(db: Session = Depends(get_db)):
    return db.query(UserModel).all()

@router.post("/users", response_model=User)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    new_user = UserModel(
        name=user.name,
        email=user.email,
        access_key=user.access_key,
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
