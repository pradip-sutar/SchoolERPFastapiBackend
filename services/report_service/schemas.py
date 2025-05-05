from pydantic import BaseModel
from datetime import date

class StudentAttendanceReportRequest(BaseModel):
    student_id: int
    start_date: date
    end_date: date

class StudentAttendanceReportResponse(BaseModel):
    student_id: int
    total_days: int
    present_days: int
    absent_days: int
    leave_days: int
    late_days: int
