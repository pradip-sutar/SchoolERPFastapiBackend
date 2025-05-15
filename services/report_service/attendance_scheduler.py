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

# Get unique student IDs from the attendance table
def get_all_student_ids_with_attendance(db: Session):
    return db.query(StudentAttendance.student_id).distinct().all()

def scheduled_attendance_report():
    print("⏰ Running scheduled attendance report...")
    db: Session = SessionLocal()
 
    try:
        request = StudentAttendanceReportRequest(
            student_id=1,
            start_date=date.today() - timedelta(days=7),
            end_date=date.today()
        )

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
