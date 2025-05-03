from db.database import Base
from sqlalchemy import Column, DateTime, Integer, String, ForeignKey, Date, Time, Enum
from sqlalchemy.orm import relationship, declarative_base
import enum
from datetime import datetime, time, date

####################### TimeTable ###########################

class TimetableType(str, enum.Enum):
    CLASS = "class"
    EXAM = "exam"
    ACTIVITY = "activity"

class TimeTable(Base):
    __tablename__ = "timetables"

    id = Column(Integer, primary_key=True, index=True)
    timetable_type = Column(Enum(TimetableType), nullable=False)
    academic_year_id = Column(Integer, ForeignKey("academic_years.id"), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    academic_year = relationship("AcademicYear", back_populates="timetables")
    class_timetable = relationship("ClassTimetable", back_populates="timetable")

###################################### period slot ###############################

class PeriodSlot(Base):
    __tablename__ = "period_slots"

    id = Column(Integer, primary_key=True, index=True)
    start_time = Column(Time, nullable=False)
    end_time = Column(Time, nullable=False)
    
    class_timetables = relationship("ClassTimetable",back_populates="period_slot")
    student_attendances = relationship("StudentAttendance", back_populates="period_slot")

################################# class TimeTable #################################

class ClassTimetable(Base):
    __tablename__ = "class_timetables"

    id = Column(Integer, primary_key=True, index=True)
    timetable_entry_id = Column(Integer, ForeignKey("timetables.id"), nullable=False)
    class_id = Column(Integer, ForeignKey("classes.id"), nullable=False)
    section_id = Column(Integer, ForeignKey("sections.id"), nullable=False)
    period_id = Column(Integer, ForeignKey("period_slots.id"), nullable=False)
    teacher_id = Column(Integer, ForeignKey("teachers.id"), nullable=False)
    subject_id = Column(Integer, ForeignKey("subjects.id"), nullable=False)
    room_id = Column(Integer, ForeignKey("infrastructure.id"), nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    timetable = relationship("TimeTable", back_populates="class_timetable")
    sections = relationship("Section", back_populates="class_timetable")
    class_info = relationship("ClassTable", back_populates="class_timetable")
    teacher = relationship("Teacher", back_populates="class_timetable")
    subject = relationship("Subject",back_populates="class_timetable")
    room = relationship("Infrastructure",back_populates="class_timetable")
    period_slot = relationship("PeriodSlot", back_populates="class_timetables")
