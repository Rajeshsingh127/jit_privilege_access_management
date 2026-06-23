from sqlalchemy.orm import Session
from app.models.users import User
from app.schema.user import UserCreate, UserResponse
from fastapi import HTTPException

def get_user_by_id(db: Session, user_id: int) -> UserResponse | None:
    user = db.query(User).filter(User.id == user_id).first()
    return UserResponse.model_validate(user) if user else None

def create_user(db: Session, user: UserCreate) -> UserResponse:
    db_user = User(username=user.username, email=user.email,hashed_pwd = user.password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return UserResponse.model_validate(db_user)

def get_all_users(db: Session) -> list[UserResponse]:
    users = db.query(User).all()
    return users

def get_user_by_username(db: Session,username: str) -> User | None: 
    user = db.query(User).filter(User.username == username).first()
    return user