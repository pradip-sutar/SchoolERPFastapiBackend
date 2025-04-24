from pydantic import BaseModel
from typing import Optional
from datetime import date, time
from enum import Enum

# Enum for timetable type
class TimetableType(str, Enum):
    CLASS = "class"
    EXAM = "exam"
    ACTIVITY = "activity"

# Schema for creating period slot
class PeriodSlotCreate(BaseModel):
    start_time: time
    end_time: time

class PeriodSlotResponse(PeriodSlotCreate):
    id: int

    class Config:
        from_attributes = True

# Create Timetable Entry
class TimetableEntryCreate(BaseModel):
    timetable_type: TimetableType
    date: date
    period_slot_id: int
    subject_id: Optional[int]
    teacher_id: Optional[int]
    section_id: Optional[int]
    room_id: Optional[int]
    description: Optional[str]

# Update Timetable Entry
class TimetableEntryUpdate(BaseModel):
    timetable_type: Optional[TimetableType]
    date: Optional[date]
    period_slot_id: Optional[int]
    subject_id: Optional[int]
    teacher_id: Optional[int]
    section_id: Optional[int]
    room_id: Optional[int]
    description: Optional[str]

# Response schema
class TimetableEntryResponse(BaseModel):
    id: int
    timetable_type: TimetableType
    date: date
    period_slot_id: int
    subject_id: Optional[int]
    teacher_id: Optional[int]
    section_id: Optional[int]
    room_id: Optional[int]
    description: Optional[str]

    class Config:
        from_attributes = True
    
