from sqlalchemy.orm import Session
from .schemas import StudentAttendanceReportRequest, StudentAttendanceReportResponse
from .repository import fetch_attendance_records
from datetime import datetime
import json

class ReportService:
    def generate_and_save_report(self, db: Session, request: StudentAttendanceReportRequest):
        records = fetch_attendance_records(db, request.student_id, request.start_date, request.end_date)

        present = sum(1 for r in records if r.status.lower() == "present")
        absent = sum(1 for r in records if r.status.lower() == "absent")
        leave = sum(1 for r in records if r.status.lower() == "leave")
        late = sum(1 for r in records if r.status.lower() == "late")
        total = len(records)

        report_data = StudentAttendanceReportResponse(
            student_id=request.student_id,
            total_days=total,
            present_days=present,
            absent_days=absent,
            leave_days=leave,
            late_days=late
        )

        # Save report as JSON file
        filename = f"attendance_report_{request.student_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, "w") as f:
            f.write(json.dumps(report_data.dict(), indent=4))

        print(f"✅ Report saved as {filename}")


# from sqlalchemy.orm import Session
# from .repository import fetch_attendance_records
# from .schemas import StudentAttendanceReportRequest, StudentAttendanceReportResponse

# def generate_student_attendance_report(db: Session, request: StudentAttendanceReportRequest) -> StudentAttendanceReportResponse:
#     records = fetch_attendance_records(db, request.student_id, request.start_date, request.end_date)

#     present = sum(1 for r in records if r.status.lower() == "present")
#     absent = sum(1 for r in records if r.status.lower() == "absent")
#     leave = sum(1 for r in records if r.status.lower() == "leave")
#     late = sum(1 for r in records if r.status.lower() == "late")
#     total = len(records)

#     return StudentAttendanceReportResponse(
#         student_id=request.student_id,
#         total_days=total,
#         present_days=present,
#         absent_days=absent,
#         leave_days=leave,
#         late_days=late
#     )
