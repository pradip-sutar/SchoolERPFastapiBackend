from sqlalchemy import Column, Integer, String, ForeignKey, Float, JSON, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from db.database import Base
from datetime import datetime

######################################3 event history ###############################

class EventHistory(Base):
    __tablename__ = 'event_history'

    id = Column(Integer, primary_key=True, index=True)
    event_id = Column(Integer, ForeignKey('events.id'), nullable=False)  # Assuming events table exists
    academic_year_id = Column(Integer, ForeignKey('academic_years.id'), nullable=False)  # Foreign key to academic_year
    event_title = Column(String, nullable=False)  # Added event_title field
    status = Column(String, default='Scheduled')  # Can be 'Completed', 'Scheduled', etc.
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, onupdate=func.now())
    photos = Column(JSON, nullable=True)  # Store photos as JSON array or URLs
    attendance = Column(JSON, nullable=True)  # Track attendance (JSON or any structured data)
    feedback_score = Column(Float, nullable=True)  # Store feedback score as a float (e.g., rating out of 5)

    # Relationships to Event and AcademicYear
    event = relationship("Event", back_populates="event_history")
    academic_year = relationship("AcademicYear", back_populates="event_history")
    participants = relationship("EventParticipant",back_populates="event_history")

    def __repr__(self):
        return f"<EventHistory {self.event_title}>"
    
############################# event paticipants #################################

class EventParticipant(Base):
    __tablename__ = "event_participants"

    id = Column(Integer, primary_key=True, index=True)
    
    event_id = Column(Integer, ForeignKey("events.id"), nullable=False)
    event_history_id = Column(Integer, ForeignKey("event_history.id"), nullable=False)

    participant_name = Column(String, nullable=False)
    role = Column(String, nullable=True)  # e.g., Student, Teacher
    status = Column(String, default="registered")
    joined_at = Column(DateTime, default=datetime.utcnow)

    event = relationship("Event", back_populates="participants")
    event_history = relationship("EventHistory", back_populates="participants")