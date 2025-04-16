from pydantic import BaseModel
from typing import Optional
from datetime import date
from enum import Enum

class GenderEnum(str, Enum):
    male = "Male"
    female = "Female"
    other = "Other"

class CasteEnum(str, Enum):
    general = "General"
    obc = "OBC"
    sc = "SC"
    st = "ST"
    other = "Other"

class ReligionEnum(str, Enum):
    hindu = "Hindu"
    muslim = "Muslim"
    christian = "Christian"
    sikh = "Sikh"
    other = "Other"

class BloodGroupEnum(str, Enum):
    a_positive = "A+"
    a_negative = "A-"
    b_positive = "B+"
    b_negative = "B-"
    ab_positive = "AB+"
    ab_negative = "AB-"
    o_positive = "O+"
    o_negative = "O-"

class StudentBase(BaseModel):
    registration_id: str
    barcode: Optional[str]
    academic_years_id: int
    first_name: str
    last_name: str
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
    phone: Optional[int]
    course_id: int
    class_table_id: int
    section_id: int
    board_name: Optional[str]
    hostel_alounces: Optional[bool]
    tc_date: Optional[date]

class StudentCreate(StudentBase):
    pass

class Student(StudentBase):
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