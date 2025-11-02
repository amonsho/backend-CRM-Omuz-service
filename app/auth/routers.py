from fastapi import APIRouter, Depends, HTTPException
from auth.schemas import LoginRequest, LoginResponse
from db.db import get_db
from sqlalchemy.orm import Session
from omuz.service import UserService
from auth.utils import verify_password, sign_jwt
from dependencies.auth import auth_user, auth_user_token
from omuz.models import BlackListedToken

router = APIRouter(prefix='/auth', tags=['Auth'])





@router.post('/login', response_model=LoginResponse)
async def login(data:LoginRequest, db: Session = Depends(get_db)):
    user = UserService(db).get_by_phone(phone_number=data.phone_number)
    if not verify_password(data.password, user.password):
        raise HTTPException(status_code=401)
    return LoginResponse(
                access_token=sign_jwt(user.id)
            )
    

@router.post('/logout', status_code=201)
async def logout(token = Depends(auth_user_token), db: Session = Depends(get_db)):

    if db.query(BlackListedToken).filter(BlackListedToken.token == token).first():
        return {"detail": "You are only logged out"}

    blacklist = BlackListedToken(token=token)
    db.add(blacklist)
    db.commit()
    db.refresh(blacklist)
    return {"detail": "You are logged out succesfuly"}

    