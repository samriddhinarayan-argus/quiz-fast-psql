from fastapi import APIRouter,Depends
from typing import Annotated
from database import get_db
from sqlalchemy.orm import Session
from oauth2 import get_current_user
from schema import *
from services import choice

db_dependency= Annotated[Session,Depends(get_db)]

router = APIRouter(
    prefix='/choices',
    tags=['Choice']
)

@router.post('/{questions_id}')
async def add_choice(questions_id: int,db:db_dependency,choices:ChoiceBase,current_user :User = Depends(get_current_user)):
    return choice.add(questions_id,db,choices)


@router.get('/{question_id}/{choice_id}')
def check_question(question_id: int,db:db_dependency,choice_id:int,current_user :User = Depends(get_current_user)):
    return choice.check(question_id,db,choice_id)
