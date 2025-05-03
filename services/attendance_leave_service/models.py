from sqlalchemy import Column,Integer,Date,String,ForeignKey,DateTime,func,Text,Time,Enum
from sqlalchemy.orm import relationship
from db.database import Base  # assuming you have Base from your database setup
import enum

############################# Student Attendance ############################

class StudentAttendance(Base):
    __tablename__ = "student_attendance"

    id = Column(Integer, primary_key=True, index=True)

    # Foreign Keys
    student_id = Column(Integer, ForeignKey("students.admission_no", ondelete="CASCADE"), nullable=False)
    subject_id = Column(Integer, ForeignKey("subjects.id", ondelete="SET NULL"), nullable=True)
    period_id = Column(Integer, ForeignKey("period_slots.id", ondelete="SET NULL"), nullable=True)
    teacher_id = Column(Integer, ForeignKey("teachers.id", ondelete="SET NULL"), nullable=True)

    # Attendance info
    date = Column(Date, nullable=False)
    status = Column(String(10), nullable=False)  # Present, Absent, Leave, Late
    remark = Column(String(255), nullable=True)

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships (optional if needed for joins)
    students = relationship("Student", back_populates="student_attendances")
    subject = relationship("Subject", back_populates="student_attendances")
    period_slot = relationship("PeriodSlot", back_populates="student_attendances")
    teacher = relationship("Teacher", back_populates="student_attendances")

############################# Student Leave ############################

class StudentLeaveRequest(Base):
    __tablename__ = "student_leave_requests"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.admission_no", ondelete="CASCADE"))
    leave_type = Column(String(50), nullable=False)  # e.g., Sick Leave, Casual Leave
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    reason = Column(Text, nullable=True)
    status = Column(String(20), default="Pending")  # Pending, Approved, Rejected

    students = relationship("Student", back_populates="student_leave_requests")

####################### staff attendance ###########################

class StaffAttendance(Base):
    __tablename__ = "staff_attendance"
    
    id = Column(Integer, primary_key=True, index=True)
    staff_type = Column(String, nullable=False)  # "teacher" or "non_teaching"
    staff_id = Column(Integer, nullable=False)   # Refers to Teacher or Non-Teaching Staff ID
    name = Column(String, nullable=False)        # Redundant but useful for quick access
    date = Column(Date, nullable=False)
    status = Column(String, nullable=False)      # e.g., "Present", "Absent", "Leave"
    check_in = Column(Time, nullable=True)
    check_out = Column(Time, nullable=True)

########################### staff leave ###########################

class StaffTypeEnum(str, enum.Enum):
    teacher = "teacher"
    non_teaching = "non_teaching"

class LeaveStatusEnum(str, enum.Enum):
    pending = "Pending"
    approved = "Approved"
    rejected = "Rejected"

class StaffLeaveRequest(Base):
    __tablename__ = "staff_leave_requests"

    id = Column(Integer, primary_key=True, index=True)
    staff_type = Column(Enum(StaffTypeEnum), nullable=False)  # teacher or non_teaching
    staff_id = Column(Integer, nullable=False)
    name = Column(String, nullable=False)
    leave_type = Column(String, nullable=False)  # Sick, Casual, etc.
    from_date = Column(Date, nullable=False)
    to_date = Column(Date, nullable=False)
    reason = Column(Text, nullable=True)
    status = Column(Enum(LeaveStatusEnum), default=LeaveStatusEnum.pending)