from pydantic import BaseModel, ConfigDict


class classroomResponse(BaseModel):
    class_code: str
    class_name: str
    status: str
    max_students: int

    model_config = ConfigDict(from_attributes=True)
