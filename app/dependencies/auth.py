from omuz.models import User
from fastapi import Header, HTTPException, Depends
from typing import Optional
from auth.utils import decode_jwt
from omuz.service import UserService
from db.db import get_db
from sqlalchemy.orm import Session
from omuz.models import BlackListedToken


def auth_user(token: Optional[str] = Header(default=None, alias='Authorization', include_in_schema=False), db: Session = Depends(get_db)) -> User:
    if token == None:
        raise HTTPException(status_code=401)
    token = token.split(' ')[1] if token.startswith('Bearer ') else token

    if db.query(BlackListedToken).filter(BlackListedToken.token == token).first():
        raise HTTPException(status_code=401, detail='You are logged out')

    user_id = decode_jwt(token=token)
    if user_id == None:
        raise HTTPException(status_code=401)
    return UserService(db).get_one(pk=user_id)

def auth_user_token(token: Optional[str] = Header(default=None, alias='Authorization', include_in_schema=False)) -> User:
    if token == None:
        raise HTTPException(status_code=401)
    token = token.split(' ')[1] if token.startswith('Bearer ') else token
    user_id = decode_jwt(token=token)
    if user_id == None:
        raise HTTPException(status_code=401)
    return token
    


    
    