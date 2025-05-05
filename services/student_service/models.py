from sqlalchemy import Column, String, Integer, ForeignKey, Boolean, Date, BigInteger, Enum , LargeBinary
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.sqlite import BLOB
from db.database import Base
import enum

######################## students table ########################
# Enums for choice fields
class AcademicYearEnum(str, enum.Enum):
    y_2023_2024 = "2023-2024"
    y_2024_2025 = "2024-2025"
    y_2025_2026 = "2025-2026"


class CourseEnum(str, enum.Enum):
    management = "Management"
    btech = "B.Tech"
    bachelors = "Bachelors Degree"


class StreamEnum(str, enum.Enum):
    mba = "MBA"
    mca = "MCA"
    bba = "BBA"
    bca = "BCA"
    etc = "ETC"
    cs = "CS"
    eec = "EEC"


class ClassEnum(str, enum.Enum):
    sem_1 = "1st Semester"
    sem_2 = "2nd Semester"
    sem_3 = "3rd Semester"
    sem_4 = "4th Semester"
    sem_5 = "5th Semester"
    sem_6 = "6th Semester"
    sem_7 = "7th Semester"
    sem_8 = "8th Semester"


class SectionEnum(str, enum.Enum):
    a = "A"
    b = "B"
    c = "C"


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


class Student(Base):
    __tablename__ = "students"

    admission_no = Column(Integer, primary_key=True, index=True)
    registration_id = Column(String, unique=True, nullable=False)
    barcode = Column(String, unique=True, nullable=True)

    academic_year = Column(Enum(AcademicYearEnum), nullable=False)
    course = Column(Enum(CourseEnum), nullable=False)
    stream = Column(Enum(StreamEnum), nullable=False)
    student_class = Column(Enum(ClassEnum), nullable=False)
    section = Column(Enum(SectionEnum), nullable=False)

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
    guardion = Column(String, nullable=True)
    present_address = Column(String, nullable=True)
    permanent_address = Column(String, nullable=True)
    aadhar_no = Column(String, nullable=True)

    gender = Column(Enum(GenderEnum), nullable=True)
    mother_toungue = Column(String, nullable=True)
    phone = Column(String, nullable=True)

    board_name = Column(String, nullable=True)
    photo = Column(LargeBinary, nullable=True)
    birth_certificate = Column(LargeBinary, nullable=True)
    hostel_alounces = Column(Boolean, default=False)
    tc_date = Column(Date, nullable=True)

    scholarships = relationship("Scholarship", back_populates="students")
    parent = relationship("Parent", back_populates="students", uselist=False)
    memberships = relationship("ClubMembership", back_populates="students", lazy="joined")
    hall_tickets = relationship("HallTicket",back_populates="students")
    marks = relationship("Marks",back_populates="students")
    results = relationship("Result",back_populates="students")
    student_attendances = relationship("StudentAttendance", back_populates="students")
    student_leave_requests = relationship("StudentLeaveRequest", back_populates="students")
    certificates = relationship("Certificate", back_populates="students")
    certificate_requests = relationship("CertificateRequest", back_populates="students")
    fee_collections = relationship("FeeCollection", back_populates="students")
    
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

###################### club_members  #######################


class ClubMembership(Base):
    __tablename__ = "club_memberships"

    id = Column(Integer, primary_key=True, index=True)
    admission_no = Column(Integer, ForeignKey("students.admission_no"))
    club_name = Column(Integer, ForeignKey("club_details.id"))
    join_date = Column(Date)
    role = Column(String)

    students = relationship("Student", back_populates="memberships", lazy="joined")
    club = relationship("ClubDetails", back_populates="memberships", lazy="joined")