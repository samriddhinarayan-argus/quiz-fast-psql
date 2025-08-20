from fastapi import HTTPException,status
import models
from sqlalchemy.orm import Session
from schema import *

def add(questions_id: int,db:Session,choice:ChoiceBase):
    result = db.query(models.Questions).filter(models.Questions.id==questions_id).first()
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Question with id={questions_id} not available')

    db_choice = models.Choices(choice_text=choice.choice_text,is_correct = choice.is_correct,question_id=questions_id)
    db.add(db_choice)
    db.commit()
    db.refresh(db_choice)
    return 'Choice Added'

def check(question_id: int,db:Session,choice_id:int):
    ques = db.query(models.Questions).filter(models.Questions.id==question_id).first()
    if not ques:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Question with id={question_id} not available')
    result = db.query(models.Choices).filter(models.Choices.id==choice_id).first()
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Choice with id={choice_id} not available')
    if (result.question_id != question_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Choice with id={choice_id} is not for question with id={question_id}')
    if(result.is_correct == True):
        return "Correct"
    else:
        return "Incorrect"