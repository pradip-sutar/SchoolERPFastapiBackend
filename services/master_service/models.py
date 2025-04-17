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
    stream = Column(SQLAlchemyEnum(StreamEnum), nullable=False)
    total_strength = Column(Integer, nullable=False)
    duration_years = Column(Integer, nullable=False)

    students = relationship("Student",back_populates="courses")
    streams = relationship("Stream", back_populates="course")

########################### stream #########################

class Stream(Base):
    __tablename__ = "streams"

    id = Column(Integer, primary_key=True, index=True)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    stream_name = Column(String, nullable=False)
    total_year = Column(Integer)
    strength = Column(Integer)
    description = Column(Text)

    course = relationship("Course", back_populates="streams")

    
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

######################## Club Management #########################

class ClubDetails(Base):
    __tablename__ = "club_details"

    id = Column(Integer, primary_key=True, index=True)
    club_name = Column(String, nullable=False)
    date_of_create = Column(Date, nullable=False)

#################### Holiday & Calende ##########################

class HolidayCalendar(Base):
    __tablename__ = "holiday_calendar"

    id = Column(Integer, primary_key=True, index=True)
    holiday_name = Column(String, nullable=False)
    holiday_type = Column(String, nullable=False)
    holiday_date = relationship("HolidayDate", back_populates="holiday")

class HolidayDate(Base):
    __tablename__ = "holiday_date"

    id = Column(Integer, primary_key=True, index=True)
    holiday_id = Column(Integer, ForeignKey('holiday_calendar.id'), nullable=False)
    date = Column(Date, nullable=False)
    holiday = relationship("HolidayCalendar", back_populates="holiday_date")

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


################# Archived Academic Year ######################


class ArchivedData(Base):
    __tablename__ = "archived_data"

    id = Column(Integer, primary_key=True, index=True)
    archived_academic_year = Column(String, nullable=False)  # "2022-2023"
    archived_year = Column(Integer, nullable=False)          # 2023
    archived_on = Column(DateTime(timezone=True), server_default=func.now())
    reason = Column(String, nullable=True)
    status = Column(String, default="archived")  # archived, restored, etc.

    academic_years = relationship("AcademicYear", back_populates="archived_data")

################## Academic Year ######################


class AcademicYear(Base):
    __tablename__ = "academic_years"

    id = Column(Integer, primary_key=True, index=True)
    archiveddata_id = Column(Integer, ForeignKey("archived_data.id"), nullable=True)
    academic_year = Column(String, nullable=False, unique=True)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    is_active = Column(Boolean, default=False)
    is_archived = Column(Boolean, default=False)

    archived_data = relationship("ArchivedData", back_populates="academic_years")
    
    students = relationship("Student",back_populates="academic_years")

#################### class #################

class ClassTable(Base):
    __tablename__ = "class_table"

    id = Column(Integer, primary_key=True, index=True)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    year_id = Column(Integer, ForeignKey("academic_years.id"), nullable=False)
    class_name = Column(String, nullable=False)
    description = Column(String, nullable=True)

    course = relationship("Course", backref="class_table")  # assuming Course model exists
    year = relationship("AcademicYear", backref="class_table")
    sections = relationship("Section",back_populates="class_table")
    students = relationship("Student",back_populates="class_table")

    ####################### Section #######################

    
class Section(Base):
    __tablename__ = "sections"

    id = Column(Integer, primary_key=True, index=True)
    class_id = Column(Integer, ForeignKey("class_table.id"), nullable=False)
    name = Column(String, nullable=False)
    strength = Column(Integer, default=0)

    class_table = relationship("ClassTable", back_populates="sections")
    students = relationship("Student",back_populates="sections")

########################### department #######################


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

    academic_year = relationship("AcademicYear", backref="syllabus")
    course = relationship("Course", backref="syllabus")