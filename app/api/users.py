from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.repositories.user import get_all_users
from app.auth.dependencies import require_admin
from app.schema.user import UserCreate, UserResponse
from app.services.user import create_user

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/", response_model=list[UserResponse], dependencies=[Depends(require_admin)])
def get_users(db: Session = Depends(get_db)):
    return get_all_users(db)


@router.post("/", response_model=UserResponse, dependencies=[Depends(require_admin)])
def create_new_user(user: UserCreate, db: Session = Depends(get_db)):
    return create_user(db=db, user=user)
