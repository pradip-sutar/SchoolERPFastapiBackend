# teacher_service/models.py
from sqlalchemy import Column, Integer, String, Date, Float, ForeignKey
from db.database import Base  # Assumes shared Base is defined
from sqlalchemy.orm import relationship, declarative_base

class Teacher(Base):
    __tablename__ = "teachers"

    id = Column(Integer, primary_key=True, index=True)
    fname = Column(String, nullable=False)
    lname = Column(String, nullable=False)
    designation = Column(String, nullable=False)
    aadhar_no = Column(String, unique=True, nullable=False)
    dob = Column(Date, nullable=False)
    email = Column(String, unique=True, nullable=False)
    date_of_join = Column(Date, nullable=False)
    current_address = Column(String, nullable=False)
    permanent_address = Column(String, nullable=False)
    gender = Column(String, nullable=False)
    prefered_subject = Column(String, nullable=False)
    bank_name = Column(String, nullable=False)
    account_no = Column(String, nullable=False)
    ifsc_code = Column(String, nullable=False)
    phone_no = Column(String, nullable=False)
    salary = Column(Float, nullable=True)
    photo = Column(String, nullable=True)
    id_proof = Column(String, nullable=True)
    pan_no = Column(String, nullable=False)
    website = Column(String, nullable=True)
    academic_achievement = Column(String, nullable=False)
    research_project = Column(String, nullable=False)
    awards = Column(String, nullable=False)
    book_published = Column(String, nullable=False)
    research_paper = Column(String, nullable=False)
    national_seminar = Column(String, nullable=False)
    seminar_paper_count = Column(Integer, nullable=False)
    qualification = Column(String, nullable=False)

    class_timetable = relationship("ClassTimetable",back_populates="teacher") 
    invigilators = relationship("Invigilator",back_populates="teacher")
    student_attendances = relationship("StudentAttendance", back_populates="teacher")
    salaries = relationship("StaffSalary", back_populates="teacher")
    questions = relationship("QuestionBank", back_populates="teacher")

class NonTeachingStaff(Base):
    __tablename__ = "non_teaching_staff"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)  # or "profiles.id" or whatever table you're linking to
    fname = Column(String, nullable=False)
    lname = Column(String, nullable=False)
    designation = Column(String, nullable=False)
    dob = Column(Date, nullable=False)
    aadhar_no = Column(String, nullable=False, unique=True)
    date_of_join = Column(Date, nullable=False)
    present_address = Column(String, nullable=False)
    permanent_address = Column(String, nullable=False)
    gender = Column(String, nullable=False)
    pan = Column(String, nullable=False, unique=True)
    bank_name = Column(String, nullable=False)
    account_no = Column(String, nullable=False)
    IFSC_no = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True)
    phone_no = Column(String, nullable=False)
    salary = Column(Float, nullable=True)
    photo = Column(String, nullable=True)  # store path or URL
    id_proof = Column(String, nullable=True)  # store path or URL
    qualification = Column(String, nullable=False)

    salaries = relationship("StaffSalary", back_populates="non_teaching_staff")