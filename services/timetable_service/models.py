from db.database import Base
from sqlalchemy import Column, Integer, String, ForeignKey, Date, Time, Enum
from sqlalchemy.orm import relationship, declarative_base
import enum

class TimetableType(str, enum.Enum):
    CLASS = "class"
    EXAM = "exam"
    ACTIVITY = "activity"

class PeriodSlot(Base):
    __tablename__ = "period_slots"

    id = Column(Integer, primary_key=True, index=True)
    start_time = Column(Time, nullable=False)
    end_time = Column(Time, nullable=False)
    
    timetable_entries = relationship("TimetableEntry",back_populates="period_slot")

class TimetableEntry(Base):
    __tablename__ = "timetable_entries"

    id = Column(Integer, primary_key=True, index=True)
    timetable_type = Column(Enum(TimetableType), nullable=False)
    date = Column(Date, nullable=False)

    period_slot_id = Column(Integer, ForeignKey("period_slots.id"))
    subject_id = Column(Integer, ForeignKey("subjects.id"), nullable=True)
    teacher_id = Column(Integer, ForeignKey("teachers.id"), nullable=True)           # FK from teacher table
    section_id = Column(Integer, ForeignKey("sections.id"), nullable=True)           # FK from section table
    room_id = Column(Integer, ForeignKey("infrastructure.id"), nullable=True)        # FK from infrastructure

    description = Column(String, nullable=True)

    # Relationships
    sections = relationship("Section", back_populates="timetable_entries")
    subject = relationship("Subject",back_populates="timetable_entries")
    period_slot = relationship("PeriodSlot",back_populates="timetable_entries")
    teacher = relationship("Teacher",back_populates="timetable_entries")
    room = relationship("Infrastructure",back_populates="timetable_entries")
