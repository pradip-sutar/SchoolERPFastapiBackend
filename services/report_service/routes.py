from fastapi import APIRouter, Depends, BackgroundTasks
from sqlalchemy.orm import Session
from .service import ReportService
from .schemas import StudentAttendanceReportRequest
from db.database import get_db  # assuming your db session is from here
from . attendance_scheduler import scheduler, scheduled_attendance_report
from fastapi import Query

router = APIRouter(tags=["Attendance-Reports"])
report_service = ReportService()

# report generate and save after api call the task will run in background

@router.post("/student-attendance/")
def student_attendance_report_background(
    request: StudentAttendanceReportRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    background_tasks.add_task(report_service.generate_and_save_report, db, request)
    return {"message": "Report generation started in background"}

# report willbe generated automatically every 10 min

@router.post("/schedule/interval")
def update_interval(minutes: int = Query(..., gt=0)):
    scheduler.reschedule_job("auto_attendance", trigger='interval', minutes=minutes)
    return {"message": f"Scheduler interval updated to every {minutes} minutes"}

#normal api call for report generation

# from fastapi import APIRouter, Depends
# from sqlalchemy.orm import Session
# from db.database import get_db
# from .schemas import *
# from . service import *

# router = APIRouter(tags=["Attendance-Reports"])

# @router.post("/student-attendance/", response_model=StudentAttendanceReportResponse)
# def student_attendance_report(request: StudentAttendanceReportRequest, db: Session = Depends(get_db)):
#     return generate_student_attendance_report(db, request)
