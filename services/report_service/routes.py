from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db.database import get_db
from .schemas import *
from . service import *

router = APIRouter(tags=["Attendance-Reports"])

@router.post("/student-attendance/", response_model=StudentAttendanceReportResponse)
def student_attendance_report(request: StudentAttendanceReportRequest, db: Session = Depends(get_db)):
    return generate_student_attendance_report(db, request)
