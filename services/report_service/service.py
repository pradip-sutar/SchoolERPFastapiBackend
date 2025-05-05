from sqlalchemy.orm import Session
from .repository import fetch_attendance_records
from .schemas import StudentAttendanceReportRequest, StudentAttendanceReportResponse

def generate_student_attendance_report(db: Session, request: StudentAttendanceReportRequest) -> StudentAttendanceReportResponse:
    records = fetch_attendance_records(db, request.student_id, request.start_date, request.end_date)

    present = sum(1 for r in records if r.status.lower() == "present")
    absent = sum(1 for r in records if r.status.lower() == "absent")
    leave = sum(1 for r in records if r.status.lower() == "leave")
    late = sum(1 for r in records if r.status.lower() == "late")
    total = len(records)

    return StudentAttendanceReportResponse(
        student_id=request.student_id,
        total_days=total,
        present_days=present,
        absent_days=absent,
        leave_days=leave,
        late_days=late
    )
