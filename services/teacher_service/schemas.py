# teacher_service/schemas.py
from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date

class TeacherBase(BaseModel):
    fname: str
    lname: str
    designation: str
    aadhar_no: str
    dob: date
    email: EmailStr
    date_of_join: date
    current_address: str
    permanent_address: str
    gender: str
    prefered_subject: str
    bank_name: str
    account_no: str
    ifsc_code: str
    phone_no: str
    pan_no: str
    academic_achievement: str
    research_project: str
    awards: str
    book_published: str
    research_paper: str
    national_seminar: str
    seminar_paper_count: int
    qualification: str

    salary: Optional[float] = None
    website: Optional[str] = None
    photo: Optional[str] = None  # file paths or URLs
    id_proof: Optional[str] = None

class TeacherCreate(TeacherBase):
    pass
class TeacherUpdate(TeacherBase):
    pass
class TeacherOut(TeacherBase):
    id: int

    class Config:
        from_attributes = True


class NonTeachingStaffBase(BaseModel):
    fname: str
    lname: str
    designation: str
    dob: date
    aadhar_no: str
    date_of_join: date
    present_address: str
    permanent_address: str
    gender: str
    pan: str
    bank_name: str
    account_no: str
    IFSC_no: str
    email: EmailStr
    phone_no: str
    salary: Optional[float] = None
    photo: Optional[str] = None
    id_proof: Optional[str] = None
    qualification: str


class NonTeachingStaffCreate(NonTeachingStaffBase):
    pass


class NonTeachingStaffUpdate(NonTeachingStaffBase):
    pass


class NonTeachingStaffOut(NonTeachingStaffBase):
    id: int

    class Config:
        from_attributes = True