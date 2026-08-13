from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy import or_
from sqlalchemy.orm import Session

from database import get_db
from models.student import Student
from schemas.reponse import success_reponse

router = APIRouter(prefix="/students", tags=["student"])


@router.get("")
def get_student(
    request: Request,
    search: Optional[str] = None,
    class_id: Optional[int] = None,
    db: Session = Depends(get_db),
):
    query = db.query(Student)

    if search:
        query = query.filter(
            or_(
                Student.full_name.ilike(f"%{search}%"),
                Student.student_code.ilike(f"%{search}%"),
                Student.email.ilike(f"%{search}%"),
            )
        )

    if class_id:
        query = query.filter(Student.class_id == class_id)

    student = query.all()

    return success_reponse(
        status_code=status.HTTP_200_OK,
        message="Lấy danh sách thành công",
        data=student,
        path=str(request.url.path),
    )
