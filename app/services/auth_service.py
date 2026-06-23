from sqlalchemy.orm import Session
from app.repositories.user import get_user_by_username
from app.db.session import get_db
from fastapi import Depends, HTTPException
from app.auth.security import verify_password,generate_access_token
from app.schema.auth import TokenResponse


def auth_user_service(db,userinfo) -> TokenResponse:
    user = get_user_by_username(db,username = userinfo.username)
    if user == None: 
        raise HTTPException(
            status_code=401,
            detail="invalid user"
        )

    if verify_password(userinfo.password,user.hashed_pwd):
        token = generate_access_token({"sub": str(user.id)})
        return {
            "token": token,
            "type": "bearer"
            }
        
    else: 
        raise HTTPException(
            status_code=401,
            detail="creds are invalid"
        )

