from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from schemas.classroom import classroomResponse


class StudentCreate(BaseModel):
    student_code: str = Field(..., min_length=3, max_length=20)
    full_name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    age: int = Field(..., ge=16, le=60)
    gender: Literal["male", "female", "other"]
    class_id: int = Field(..., ge=1)


class StudentReponse(BaseModel):
    student_code: str
    full_name: str
    email: str
    age: int
    gender: str
    classroom: classroomResponse

    model_config = ConfigDict(from_attributes=True)

