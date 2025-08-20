from fastapi import HTTPException,status
import models
from sqlalchemy.orm import Session
from schema import *


def get_all(db: Session):
    result = db.query(models.Questions).all()
    return result

def create(question:QuestionBase,db:Session):
    db_question = models.Questions(question_text=question.question_text)
    db.add(db_question)
    db.commit()
    db.refresh(db_question)
    for choice in question.choice:
        db_choice = models.Choices(choice_text=choice.choice_text,is_correct = choice.is_correct,question_id=db_question.id)
        db.add(db_choice)
        db.commit()
    return 'created'

def get_one(question_id: int,db:Session):
    result = db.query(models.Questions).filter(models.Questions.id==question_id).first()
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Question with id={question_id} not available')
    return result 

def delete(question_id: int,db:Session):
    result = db.query(models.Questions).filter(models.Questions.id==question_id).first()
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Question with id={question_id} not available')
    db.delete(result)
    db.commit()
    return "Deleted Question"

def update(question_id:int,question:QuestionUpdate ,db:Session):
    result = db.query(models.Questions).filter(models.Questions.id==question_id)
    if not result.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Blog with id={id} not available')
    result.update({'question_text':question.question_text})
    db.commit()
    return 'updated'


