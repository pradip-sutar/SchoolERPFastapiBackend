from sqlalchemy.orm import Session
from services.attendance_leave_service.models import *
from datetime import date

def fetch_attendance_records(db: Session, student_id: int, start_date: date, end_date: date):
    return db.query(StudentAttendance).filter(
        StudentAttendance.student_id == student_id,
        StudentAttendance.date >= start_date,
        StudentAttendance.date <= end_date
    ).all()