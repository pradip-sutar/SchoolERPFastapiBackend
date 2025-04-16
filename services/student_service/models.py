from sqlalchemy import Column, String, Integer, ForeignKey, Boolean, Date, BigInteger, Enum , LargeBinary
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.sqlite import BLOB
from db.database import Base
import enum

######################## students table ########################

# Enums
class GenderEnum(str, enum.Enum):
    male = "Male"
    female = "Female"
    other = "Other"

class CasteEnum(str, enum.Enum):
    general = "General"
    obc = "OBC"
    sc = "SC"
    st = "ST"
    other = "Other"

class ReligionEnum(str, enum.Enum):
    hindu = "Hindu"
    muslim = "Muslim"
    christian = "Christian"
    sikh = "Sikh"
    other = "Other"

class BloodGroupEnum(str, enum.Enum):
    a_positive = "A+"
    a_negative = "A-"
    b_positive = "B+"
    b_negative = "B-"
    ab_positive = "AB+"
    ab_negative = "AB-"
    o_positive = "O+"
    o_negative = "O-"

# Student Table
class Student(Base):
    __tablename__ = "students"

    admission_no = Column(Integer, primary_key=True, index=True)
    registration_id = Column(String, unique=True, nullable=False)
    barcode = Column(String, unique=True, nullable=True)

    academic_years_id = Column(Integer, ForeignKey("academic_years.id"), nullable=False)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=True)
    class_roll_no = Column(String, nullable=True)
    exam_roll_no = Column(String, nullable=True)
    pen_no = Column(String, nullable=True)
    slc_no = Column(String, nullable=True)
    
    blood_group = Column(Enum(BloodGroupEnum), nullable=True)
    caste = Column(Enum(CasteEnum), nullable=True)
    religion = Column(Enum(ReligionEnum), nullable=True)

    nationality = Column(String, nullable=True)
    guardion = Column(String, nullable=True)  # Consider renaming to "guardian"
    present_address = Column(String, nullable=True)
    permanent_address = Column(String, nullable=True)
    aadhar_no = Column(String, nullable=True)

    gender = Column(Enum(GenderEnum), nullable=True)
    mother_toungue = Column(String, nullable=True)  # Consider renaming to "mother_tongue"
    phone = Column(BigInteger, nullable=True)

    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    class_table_id = Column(Integer, ForeignKey("class_table.id"), nullable=False)
    section_id = Column(Integer, ForeignKey("sections.id"), nullable=False)
    board_name = Column(String, nullable=True)

    photo = Column(LargeBinary, nullable=True)
    birth_certificate = Column(LargeBinary, nullable=True)

    hostel_alounces = Column(Boolean, default=False)
    tc_date = Column(Date, nullable=True)

    academic_years = relationship("AcademicYear",back_populates="students")
    courses = relationship("Course",back_populates="students")
    class_table = relationship("ClassTable",back_populates="students")
    sections = relationship("Section",back_populates="students")
    scholarships = relationship("Scholarship", back_populates="students")
    parent = relationship("Parent", back_populates="students", uselist=False)

###################### scholarships  #######################


class Scholarship(Base):
    __tablename__ = "scholarships"

    id = Column(Integer, primary_key=True, index=True)
    admission_no = Column(Integer, ForeignKey("students.admission_no"), nullable=False)
    scholarship_name = Column(String)
    status = Column(String)
    award = Column(String)
    amount = Column(Integer)
    received_date = Column(Date)
    eligibility = Column(String)
    approval = Column(String)
    category = Column(String)

    students = relationship("Student", back_populates="scholarships")

###################### parents  #######################


class Parent(Base):
    __tablename__ = "parents"

    id = Column(Integer, primary_key=True, index=True)
    admission_no = Column(Integer, ForeignKey("students.admission_no"), nullable=False)
    
    mother_name = Column(String)
    mother_qualification = Column(String)
    mother_occupation = Column(String)
    mother_aadhar_no = Column(String)
    
    father_name = Column(String)
    father_qualifications = Column(String)
    father_occupation = Column(String)
    father_aadhar_no = Column(String)
    
    contact_no = Column(String)

    students = relationship("Student", back_populates="parent")

