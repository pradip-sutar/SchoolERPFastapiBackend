from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List

######################################3 event history ###############################

class EventHistoryBase(BaseModel):
    event_title: str  # Added event_title
    status: Optional[str] = 'Scheduled'  # Default status as Scheduled
    photos: Optional[List[str]] = None  # List of photo URLs
    attendance: Optional[dict] = None  # Attendance data (could be JSON or structured data)
    feedback_score: Optional[float] = None  # Rating or feedback score for the event

class EventHistoryCreate(EventHistoryBase):
    academic_year_id: int  # Include academic year during creation
    event_id: int

class EventHistoryUpdate(EventHistoryBase):
    status: Optional[str] = None
    photos: Optional[List[str]] = None
    attendance: Optional[dict] = None
    feedback_score: Optional[float] = None

class EventHistory(EventHistoryBase):
    id: int
    event_id: int
    academic_year_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

############################# event paticipants #################################

class EventParticipantBase(BaseModel):
    event_id: int
    event_history_id: int
    participant_name: str
    role: str
    status: str = "registered"

class EventParticipantCreate(EventParticipantBase):
    pass

class EventParticipantUpdate(BaseModel):
    participant_name: str | None = None
    role: str | None = None
    status: str | None = None

class EventParticipantRead(EventParticipantBase):
    id: int
    joined_at: datetime

    class Config:
        from_attributes = True