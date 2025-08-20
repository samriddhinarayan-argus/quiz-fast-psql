from datetime import timedelta
from tokenize import Token
from fastapi import APIRouter,HTTPException,Depends,status
from typing import Annotated

from fastapi.security import OAuth2PasswordRequestForm
from hashing import Hash
import models
from database import get_db
from sqlalchemy.orm import Session
from schema import *
from tokens import ACCESS_TOKEN_EXPIRE_MINUTES, create_access_token

db_dependency= Annotated[Session,Depends(get_db)]

router = APIRouter(
    tags=['Auth']
)

@router.post('/login')
def login(request:OAuth2PasswordRequestForm=Depends(),db:Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email==request.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Invalid user')
    if not Hash.verify(user.password,request.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Invalid Password')
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email})
    return Token(access_token=access_token, token_type="bearer")