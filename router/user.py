from fastapi import APIRouter,HTTPException,Depends,status
from typing import Annotated
from hashing import Hash
import models
from database import get_db
from sqlalchemy.orm import Session
from schema import *

db_dependency= Annotated[Session,Depends(get_db)]

router = APIRouter(
    tags=["USER"]
)

@router.post('/user')
def create_user(request:User,db:Session = Depends(get_db)):
    new_user = models.User(name=request.name,email=request.email,password=Hash.crypt(request.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get('/user',status_code=status.HTTP_200_OK,response_model=List[ShowUser])
def all(db:Session = Depends(get_db)):
    users = db.query(models.User).all()
    return users