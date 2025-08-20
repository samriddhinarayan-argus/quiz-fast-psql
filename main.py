from fastapi import FastAPI
import models
from database import engine
from schema import *
from router import auth, choice,question, user

app=FastAPI()

models.Base.metadata.create_all(bind=engine)

app.include_router(question.router)
app.include_router(choice.router)
app.include_router(user.router)
app.include_router(auth.router)