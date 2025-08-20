from fastapi import APIRouter,Depends,status
from typing import Annotated
from database import get_db
from sqlalchemy.orm import Session
from oauth2 import get_current_user
from schema import *
from services import question

db_dependency= Annotated[Session,Depends(get_db)]

router = APIRouter(
    prefix='/questions',
    tags=['Question']
)


@router.get('/')
async def all_questions(db:db_dependency):
    return question.get_all(db)

@router.post('/')
async def create_question(questions:QuestionBase,db:db_dependency,current_user :User = Depends(get_current_user)):
    return question.create(questions,db)


@router.get('/{questions_id}',response_model=ShowQuestion)
async def read_question(question_id: int,db:db_dependency,current_user :User = Depends(get_current_user)):
    return question.get_one(question_id,db)


@router.delete('/{question_id}')
def delete_question(question_id: int,db:db_dependency,current_user :User = Depends(get_current_user)):
    return question.delete(question_id,db) 

@router.patch('/{question_id}',status_code=status.HTTP_202_ACCEPTED)
def updates(question_id:int,questions:QuestionUpdate ,db:db_dependency,current_user :User = Depends(get_current_user)):
    return question.update(question_id,questions,db)
