from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.auth.security import verify_access_token
from app.db.session import get_db
from app.repositories.user import get_user_by_id

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    payload = verify_access_token(token=token)
    if payload == None: 
        raise HTTPException(status_code=401, detail="invalid token")
    
    user_id = payload.get("sub")
    if user_id == None:
        raise HTTPException(
            status_code=401, 
            detail="token not valid"
        )
    

    user = get_user_by_id(db=db, user_id=int(user_id))

    if user == None: 
        raise HTTPException(
            status_code=401, 
            detail="token not valid"
        )

    return user


def require_admin(current_user = Depends(get_current_user)):
    if current_user.role == "ADMIN" :
        return current_user

    raise HTTPException(
        status_code=403,
        detail="You are not admin boii"
    )