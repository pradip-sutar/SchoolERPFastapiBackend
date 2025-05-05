from sqlalchemy import Column, Integer, String, ForeignKey ,Text ,Boolean,Date
from sqlalchemy.orm import relationship
from db.database import Base
from services.master_service.models import Designation  # Import for relationship reference

class InstituteStaff(Base):
    __tablename__ = "institute_staff"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    designation_id = Column(Integer, ForeignKey("designations.id"))

    designation = relationship("Designation",backref="institute_staff")

############################# institute_profile ###############################

class InstituteProfile(Base):
    __tablename__ = "institute_profile"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    address = Column(Text, nullable=False)
    contact_phone = Column(String(15), nullable=False)
    contact_email = Column(String, nullable=False)
    website = Column(String, nullable=True)
    social_media_link = Column(String, nullable=True)
    logo = Column(String, nullable=True)
    affiliation_details = Column(Text, nullable=True)
    vision_mission = Column(Text, nullable=True)
    founder_name = Column(String, nullable=True)
    history = Column(Text, nullable=True)

################ committee ###############################

class Committee(Base):
    __tablename__ = "committees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    category = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)
    created_by = Column(String(100), nullable=True)
    created_at = Column(String(50), nullable=True)

################################ committee_members ###############################


class CommitteeMember(Base):
    __tablename__ = "committee_members"
    id = Column(Integer, primary_key=True, index=True)
    role = Column(String, nullable=False)
    committee_id = Column(Integer, ForeignKey("committees.id", ondelete="CASCADE"))

    committee = relationship("Committee",backref="committee_members")

############################## principal ###############################


class Principal(Base):
    __tablename__ = "principals"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    tenure_start = Column(Date, nullable=False)
    tenure_end = Column(Date, nullable=True)
    achievements = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)

########################### subjects ###############################

class Subject(Base):
    __tablename__ = "subjects"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    code = Column(String, unique=True, nullable=False)
    credits = Column(Integer, default=3)
    department_id = Column(Integer, ForeignKey("departments.id"))
    department = relationship("Department",backref="subjects")

    class_timetable = relationship("ClassTimetable",back_populates="subject")
    marks = relationship("Marks",back_populates="subject")
    student_attendances = relationship("StudentAttendance",back_populates="subject")
    questions = relationship("QuestionBank",back_populates="subject")