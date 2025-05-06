from pydantic import BaseModel
from typing import Optional
from datetime import date
from enum import Enum
from services.master_service.schemas import ClubDetails
from .models import GenderEnum, CasteEnum, ReligionEnum, BloodGroupEnum, AcademicYearEnum, CourseEnum, StreamEnum, ClassEnum, SectionEnum

############################ Student  #######################

class StudentBase(BaseModel):
    registration_id: str
    barcode: Optional[str]

    academic_year: AcademicYearEnum
    course: CourseEnum
    stream: StreamEnum
    student_class: ClassEnum
    section: SectionEnum

    first_name: str
    last_name: Optional[str]
    class_roll_no: Optional[str]
    exam_roll_no: Optional[str]
    pen_no: Optional[str]
    slc_no: Optional[str]
    blood_group: Optional[BloodGroupEnum]
    caste: Optional[CasteEnum]
    religion: Optional[ReligionEnum]
    nationality: Optional[str]
    guardion: Optional[str]
    present_address: Optional[str]
    permanent_address: Optional[str]
    aadhar_no: Optional[str]
    gender: Optional[GenderEnum]
    mother_toungue: Optional[str]
    phone: Optional[str]
    board_name: Optional[str]
    hostel_alounces: Optional[bool]
    tc_date: Optional[date]

class StudentCreate(StudentBase):
    pass

class StudentOut(StudentBase):
    admission_no: int

    class Config:
        from_attributes = True

##################### Scholarship  #######################

class ScholarshipBase(BaseModel):
    admission_no: int
    scholarship_name: Optional[str]
    status: Optional[str]
    award: Optional[str]
    amount: Optional[int]
    received_date: Optional[date]
    eligibility: Optional[str]
    approval: Optional[str]
    category: Optional[str]

class ScholarshipCreate(ScholarshipBase):
    pass

class ScholarshipUpdate(ScholarshipBase):
    pass

class ScholarshipOut(ScholarshipBase):
    id: int

    class Config: 
        from_attributes = True

################# Parent  #######################

class ParentBase(BaseModel):
    admission_no: int
    mother_name: Optional[str] = None
    mother_qualification: Optional[str] = None
    mother_occupation: Optional[str] = None
    mother_aadhar_no: Optional[str] = None
    father_name: Optional[str] = None
    father_qualifications: Optional[str] = None
    father_occupation: Optional[str] = None
    father_aadhar_no: Optional[str] = None
    contact_no: Optional[str] = None

class ParentCreate(ParentBase):
    pass

class ParentUpdate(BaseModel):
    mother_name: Optional[str] = None
    mother_qualification: Optional[str] = None
    mother_occupation: Optional[str] = None
    mother_aadhar_no: Optional[str] = None
    father_name: Optional[str] = None
    father_qualifications: Optional[str] = None
    father_occupation: Optional[str] = None
    father_aadhar_no: Optional[str] = None
    contact_no: Optional[str] = None

class ParentOut(ParentBase):
    id: int

    class Config:
        from_attributes = True

################# Club Membership  #######################
# Base Schema
class ClubMembershipBase(BaseModel):
    admission_no: int
    club_name: int
    join_date: date
    role: str

# Create Schema
class ClubMembershipCreate(ClubMembershipBase):
    pass

# Update Schema
class ClubMembershipUpdate(BaseModel):
    join_date: Optional[date] = None
    role: Optional[str] = None

# Response Schema
class ClubMembershipOut(BaseModel):
    id: int
    admission_no: int
    club_name: int
    join_date: date
    role: str
    students: Optional[StudentOut]
    club: Optional[ClubDetails]

    class Config:
        from_attributes = True