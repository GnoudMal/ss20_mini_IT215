from fastapi import FastAPI
from base import Base
from database import engine
from router.student import router as student_router

import models.classroom
import models.student

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(student_router)


@app.get("/")
def welcome():
    return {"message": "Welcome my Website"}
