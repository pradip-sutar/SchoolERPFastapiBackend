from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime, time
from enum import Enum

############################ TimeTable ######################
# Enum for timetable type
class TimetableType(str, Enum):
    CLASS = "class"
    EXAM = "exam"
    ACTIVITY = "activity"

class TimetableType(str, Enum):
    CLASS = "class"
    EXAM = "exam"
    ACTIVITY = "activity"

class TimeTableBase(BaseModel):
    timetable_type: TimetableType
    academic_year_id: int

class TimeTableCreate(TimeTableBase):
    pass

class TimeTableUpdate(BaseModel):
    timetable_type: Optional[TimetableType]
    academic_year_id: Optional[int]

class TimeTableOut(TimeTableBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

########################## period slot #################################

class PeriodSlotCreate(BaseModel):
    start_time: time
    end_time: time

class PeriodSlotResponse(PeriodSlotCreate):
    id: int

    class Config:
        from_attributes = True

############################## class TimeTable ########################

class ClassTimetableBase(BaseModel):
    timetable_entry_id: int
    class_id: int
    section_id: int
    period_id: int
    teacher_id: int
    subject_id: int
    room_id: int

class CreateClassTimetable(ClassTimetableBase):
    pass

class UpdateClassTimetable(ClassTimetableBase):
    pass

class ShowClassTimetable(ClassTimetableBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True