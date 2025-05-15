# attendance_scheduler.py
from apscheduler.schedulers.background import BackgroundScheduler
from sqlalchemy.orm import Session
from . schemas import StudentAttendanceReportRequest
from . service import ReportService
from db.database import SessionLocal  # assuming you use SessionLocal for DB session
from datetime import date, timedelta
import pytz
from services.attendance_leave_service.models import StudentAttendance # this to generate all students attendance report

report_service = ReportService()

def get_all_student_ids_with_attendance(db: Session):
    return db.query(StudentAttendance.student_id).distinct().all()

def scheduled_attendance_report():
    print("⏰ Running scheduled attendance report...")
    db: Session = SessionLocal()
    try:
        student_ids = get_all_student_ids_with_attendance(db)
        if not student_ids:
            print("❌ No students with attendance records found.")
            return
        start_date = date.today() - timedelta(days=7)
        end_date = date.today()

        for sid_tuple in student_ids:
            student_id = sid_tuple[0]  # tuple (student_id,)
            request = StudentAttendanceReportRequest(
                student_id=student_id,
                start_date=start_date,
                end_date=end_date
            )
            print(f"📊 Generating report for student ID: {student_id}")
            report_service.generate_and_save_report(db, request)

    except Exception as e:
        print(f"❌ Error in scheduled job: {e}")
    finally:
        db.close()

scheduler = BackgroundScheduler(timezone=pytz.timezone("Asia/Kolkata"))
scheduler.add_job(scheduled_attendance_report, 'interval', minutes=5,id="auto_attendance")  # runs every 10 min

def start_scheduler():
    scheduler.start()
    print("✅ Scheduler started")
