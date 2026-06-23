from app.repositories.user import create_user as repo_create_user
from sqlalchemy.orm import Session
from app.schema.user import UserCreate
from app.auth.security import hash_password
def create_user(db:Session,user: UserCreate): 
    hashPwd = hash_password(user.password)
    user.password = hashPwd
    return repo_create_user(db=db,user=user)