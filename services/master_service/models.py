from sqlalchemy import Column, Integer, String, DateTime,Enum as SQLAlchemyEnum ,Text,Date,ForeignKey ,Time,Boolean
from datetime import datetime
from db.database import Base
from .enums import StreamEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from sqlalchemy import JSON

##################### vehicle #########################

class Vehicle(Base):
    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True, index=True)
    vehicle_regd_no = Column(String, unique=True, index=True, nullable=False)
    vehicle_no = Column(String, nullable=False)
    seating_capacity = Column(Integer, nullable=False)
    date_added = Column(DateTime, default=datetime.utcnow)

##################### Courses #########################

class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    course_name = Column(String, nullable=False)
    total_strength = Column(Integer, nullable=False)
    duration_years = Column(Integer, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


    # students = relationship("Student",back_populates="courses")
    streams = relationship("Stream", back_populates="course")
    syllabus = relationship("Syllabus", back_populates="course")
    certificates = relationship("Certificate", back_populates="course")

########################### stream #########################

class Stream(Base):
    __tablename__ = "streams"

    id = Column(Integer, primary_key=True, index=True)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    stream_name = Column(String, nullable=False)
    total_year = Column(Integer)
    strength = Column(Integer)
    description = Column(Text)

    classes = relationship("ClassTable", back_populates="stream", cascade="all, delete")
    course = relationship("Course", back_populates="streams")
    fee_collections = relationship("FeeCollection", back_populates="stream")

#################### class #################

class ClassTable(Base):
    __tablename__ = "classes"

    id = Column(Integer, primary_key=True, index=True)
    stream_id = Column(Integer, ForeignKey("streams.id", ondelete="CASCADE"), nullable=False)
    class_name = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    stream = relationship("Stream", back_populates="classes")  # Add this to StreamModel too
    sections = relationship("Section", back_populates="class_info")
    class_timetable = relationship("ClassTimetable",back_populates="class_info")

####################### Section #######################


class Section(Base):
    __tablename__ = "sections"
    
    id = Column(Integer, primary_key=True, index=True)
    section_name = Column(String, nullable=False)
    class_id = Column(Integer, ForeignKey("classes.id", ondelete="CASCADE"), nullable=False)
    student_strength = Column(Integer, default=0)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    class_info = relationship("ClassTable", back_populates="sections")
    class_timetable = relationship("ClassTimetable", back_populates="sections")
    
######################### Institute Profile Management #########################

class InstituteProfile(Base):
    __tablename__ = "institute_profiles"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    address = Column(String, nullable=False)
    contact_phone = Column(String, nullable=False)
    contact_email = Column(String, nullable=False)
    website = Column(String, nullable=True)
    social_media_links = Column(JSON, nullable=True)
    logo = Column(String, nullable=True)
    affiliation_details = Column(String, nullable=True)
    vision_mission = Column(String, nullable=True)
    founder_name = Column(String, nullable=True)
    history = Column(String, nullable=True)
    established_year = Column(Integer, nullable=True)
    principal_name = Column(String, nullable=True)
    student_capacity = Column(Integer, nullable=True)
    accreditation = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

####################### Infrastructure Management #########################

class Infrastructure(Base):
    __tablename__ = "infrastructure"

    id = Column(Integer, primary_key=True, index=True)
    room_name = Column(String, nullable=False)
    room_type = Column(String, nullable=False)
    capacity = Column(Integer, nullable=False)

    class_timetable = relationship("ClassTimetable",back_populates="room")
    invigilators =relationship("Invigilator",back_populates="room")

######################## Club Management #########################

class ClubDetails(Base):
    __tablename__ = "club_details"

    id = Column(Integer, primary_key=True, index=True)
    club_name = Column(String, nullable=False)
    date_of_create = Column(Date, nullable=False)

    memberships = relationship("ClubMembership", back_populates="club")

#################### Holiday_Calende ##########################

class HolidayCalendar(Base):
    __tablename__ = "holiday_calendar"

    id = Column(Integer, primary_key=True, index=True)
    holiday_name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    created_by = Column(String(100), nullable=True)

############################# events #############################

class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)
    event_type = Column(String, nullable=False)
    event_name = Column(String, nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    venue = Column(String, nullable=False)
    guest_speaker = Column(String)
    budget = Column(Integer)
    description = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    event_approval = Column(String, default="Pending")  # Pending / Approved / Rejected

    event_history =relationship("EventHistory", back_populates="event")
    participants =relationship("EventParticipant",back_populates="event")

########################## Exam  ###############################

class Exam(Base):
    __tablename__ = "exams"

    id = Column(Integer, primary_key=True, index=True)
    exam_name = Column(String, nullable=False)
    exam_type = Column(String, nullable=False)
    subjects = Column(String, nullable=False)
    exam_date = Column(Date, nullable=False)
    exam_start_time = Column(Time, nullable=False)
    duration = Column(String, nullable=False)  # e.g. "2h 30m"
    mode = Column(String, nullable=False)      # e.g. Online, Offline
    total_mark = Column(Integer, nullable=False)

    invigilators =relationship("Invigilator",back_populates="exam")
    hall_tickets = relationship("HallTicket",back_populates="exam")
    marks = relationship("Marks",back_populates="exam")
    results = relationship("Result",back_populates="exam")

##########################  Academic_year  ###############################

class AcademicYear(Base):
    __tablename__ = "academic_years"

    id = Column(Integer, primary_key=True, index=True)
    academic_year = Column(String, unique=True, nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    is_current = Column(Boolean, default=False)
    is_archived = Column(Boolean, default=False)
    status = Column(String, default="active")  # active/inactive
    last_updated = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_at = Column(DateTime, default=datetime.utcnow)
   
    syllabus = relationship("Syllabus", back_populates="academic_year")
    timetables = relationship("TimeTable", back_populates="academic_year")
    event_history = relationship("EventHistory", back_populates="academic_year")
    fee_collections = relationship("FeeCollection", back_populates="academic_year")

########################  Department  ###############################

class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True, index=True)
    department_type = Column(String, nullable=False)  # Choices can be validated in schema
    department_name = Column(String, nullable=False, unique=True)
    description = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

######################## designation #######################

class Designation(Base):

    __tablename__ = "designations"

    id = Column(Integer, primary_key=True, index=True)
    designation_type = Column(String, nullable=False)
    title = Column(String, nullable=False, unique=True)
    description = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

############################ sylabus #############################

class Syllabus(Base):
    __tablename__ = "syllabus"

    id = Column(Integer, primary_key=True, index=True)
    academic_year_id = Column(Integer, ForeignKey("academic_years.id"), nullable=False)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    subject_version = Column(String, nullable=False)
    description = Column(String, nullable=True)
    finalized = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    academic_year = relationship("AcademicYear",back_populates="syllabus")
    course = relationship("Course", back_populates="syllabus")
    syllabus_units = relationship("SyllabusUnit",back_populates="syllabus")