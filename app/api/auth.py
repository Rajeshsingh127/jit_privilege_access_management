from fastapi import APIRouter,Depends
from app.db.session import get_db
from sqlalchemy.orm import Session
from app.schema.auth import LoginRequest,TokenResponse
from app.services.auth_service import auth_user_service
router = APIRouter(prefix="/auth",tags=["auth api call"])

@router.post("/login")
def auth_user(userinfo: LoginRequest,db: Session = Depends(get_db)) -> TokenResponse:
    return auth_user_service(userinfo=userinfo,db=db)


