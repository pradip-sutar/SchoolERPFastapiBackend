from sqlalchemy.orm import Session
from services.attendance_leave_service.models import *

def fetch_attendance_records(db, student_id: int, start_date, end_date):
    # Example placeholder: Replace with actual DB fetch
    class Record:
        def __init__(self, status):
            self.status = status

    return [
        Record("present"),
        Record("absent"),
        Record("late"),
        Record("present"),
        Record("leave"),
    ]


# def fetch_attendance_records(db: Session, student_id: int, start_date, end_date):
#     return db.query(StudentAttendance).filter(
#         StudentAttendance.student_id == student_id,
#         StudentAttendance.date >= start_date,
#         StudentAttendance.date <= end_date
#     ).all()
