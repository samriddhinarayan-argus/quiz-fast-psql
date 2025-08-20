from pydantic import BaseModel
from typing import List, Optional


class ChoiceBase(BaseModel):
    choice_text: str
    is_correct: bool
    class Config:
        from_attributes = True

class QuestionBase(BaseModel):
    question_text : str
    choice : List[ChoiceBase]

class QuestionUpdate(BaseModel):
    question_text : str

class ShowChoice(BaseModel):
    choice_text: str
    id:int

class ShowQuestion(BaseModel):
    question_text : str
    choice : List[ShowChoice]=[]
    class Config:
        from_attributes = True

class User(BaseModel):
    name: str
    email : str
    password : str


class ShowUser(BaseModel):
    name: str
    email : str

class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    email: str | None = None