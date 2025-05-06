from pydantic import BaseModel,EmailStr
from datetime import datetime,date
from .enums import StreamEnum
from typing import Optional ,Literal ,Dict
from datetime import date, time

##################### vehicle #########################

class VehicleBase(BaseModel):
    vehicle_regd_no: str
    vehicle_no: str
    seating_capacity: int

class VehicleCreate(VehicleBase):
    pass

class VehicleUpdate(VehicleBase):
    pass

class VehicleOut(VehicleBase):
    id: int
    date_added: datetime
    class Config:
        from_attributes = True

##################### Courses #########################

class CourseBase(BaseModel):
    course_name: str
    total_strength: int
    duration_years: int

class CourseCreate(CourseBase):
    pass

class CourseUpdate(CourseBase):
    pass

class CourseOut(CourseBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

########################### stream #########################

class StreamBase(BaseModel):
    course_id: int
    stream_name: str
    total_year: Optional[int] = None
    strength: Optional[int] = None
    description: Optional[str] = None

class StreamCreate(StreamBase):
    pass

class StreamUpdate(BaseModel):
    stream_name: Optional[str]
    total_year: Optional[int]
    strength: Optional[int]
    description: Optional[str]

class StreamOut(StreamBase):
    id: int
    course: CourseOut  # nested response

    class Config:
        from_attributes = True

#################### class #################

class ClassBase(BaseModel):
    stream_id: int
    class_name: str
    description: Optional[str] = None

class ClassCreate(ClassBase):
    pass

class ClassUpdate(BaseModel):
    class_name: Optional[str]
    description: Optional[str]

class ClassOut(ClassBase):
    id: int
    stream: StreamOut  # Nested stream -> course

    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

####################### Section #######################

class SectionCreate(BaseModel):
    section_name: str
    class_id: int
    student_strength: Optional[int] = 0

class SectionUpdate(BaseModel):
    section_name: Optional[str]
    student_strength: Optional[int]

class SectionOut(BaseModel):
    id: int
    section_name: str
    student_strength: int
    created_at: Optional[datetime]
    updated_at: Optional[datetime]
    class_info: ClassOut

    class Config:
        from_attributes = True

######################### Institute Profile Management #########################
 
class InstituteProfileBase(BaseModel):
    name: str
    address: str
    contact_phone: str
    contact_email: EmailStr
    website: Optional[str] = None
    social_media_links: Optional[Dict[str, str]] = None
    logo: Optional[str] = None
    affiliation_details: Optional[str] = None
    vision_mission: Optional[str] = None
    founder_name: Optional[str] = None
    history: Optional[str] = None
    established_year: Optional[int] = None
    principal_name: Optional[str] = None
    student_capacity: Optional[int] = None
    accreditation: Optional[str] = None

class InstituteProfileCreate(InstituteProfileBase):
    pass

class InstituteProfileUpdate(InstituteProfileBase):
    pass

class InstituteProfileOut(InstituteProfileBase):
    # id: int
    # created_at: datetime
    # updated_at: Optional[datetime]
    
    class Config:
        from_attributes = True

####################### Infrastructure Management #########################

class InfrastructureBase(BaseModel):
    room_name: str
    room_type: str
    capacity: int

class InfrastructureCreate(InfrastructureBase):
    pass

class InfrastructureUpdate(InfrastructureBase):
    pass

class InfrastructureInDBBase(InfrastructureBase):
    id: int

    class Config:
        from_attributes = True

class Infrastructure(InfrastructureInDBBase):
    pass

######################## Club Management #########################

class ClubDetailsBase(BaseModel):
    club_name: str
    date_of_create: date

class ClubDetailsCreate(ClubDetailsBase):
    pass

class ClubDetailsUpdate(ClubDetailsBase):
    pass

class ClubDetailsInDBBase(ClubDetailsBase):
    id: int

    class Config:
        from_attributes = True

class ClubDetails(ClubDetailsInDBBase):
    pass

#################### Holiday_Calende ##########################

class HolidayBase(BaseModel):
    holiday_name: str
    description: Optional[str]
    start_date: date
    end_date: date
    created_by: Optional[str]

class HolidayCreate(HolidayBase):
    pass

class HolidayUpdate(HolidayBase):
    pass

class HolidayOut(HolidayBase):
    id: int

    class Config:
        from_attributes = True
        
####################  EVENTS   ##########################

class EventBase(BaseModel):
    event_type: str
    event_name: str
    start_date: date
    end_date: date
    venue: str
    guest_speaker: Optional[str] = None
    budget: Optional[int] = None
    description: Optional[str] = None
    event_approval: Optional[str] = "Pending"

class EventCreate(EventBase):
    pass

class EventUpdate(EventBase):
    pass

class EventOut(EventBase):
    id: int
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

##########################  EXAM  ###############################

class ExamBase(BaseModel):
    exam_name: str
    exam_type: str
    subjects: str
    exam_date: date
    exam_start_time: time
    duration: str
    mode: str
    total_mark: int

class ExamCreate(ExamBase):
    pass

class ExamUpdate(ExamBase):
    pass

class ExamOut(ExamBase):
    id: int
    class Config:
        from_attributes = True

############################# Academic Year #############################

class AcademicYearBase(BaseModel):
    academic_year: str
    start_date: date
    end_date: date
    is_current: Optional[bool] = False
    is_archived: Optional[bool] = False
    status: Optional[str] = "active"

class AcademicYearCreate(AcademicYearBase):
    pass

class AcademicYearUpdate(AcademicYearBase):
    pass

class AcademicYearOut(AcademicYearBase):
    id: int
    last_updated: datetime
    created_at: datetime

    class Config:
        from_attributes = True

############################ department #############################

class DepartmentBase(BaseModel):
    department_type: Literal["Academic", "Administrative", "Support"]
    department_name: str
    description: Optional[str] = None

class DepartmentCreate(DepartmentBase):
    pass

class DepartmentUpdate(DepartmentBase):
    pass

class DepartmentOut(DepartmentBase):
    id: int
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

############################ designation #############################

class DesignationBase(BaseModel):
    designation_type: str
    title: str
    description: Optional[str] = None

class DesignationCreate(DesignationBase):
    pass

class DesignationUpdate(DesignationBase):
    pass

class DesignationOut(DesignationBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

############################ sylabus #############################

class SyllabusBase(BaseModel):
    academic_year_id: int
    course_id: int
    subject_version: str
    description: Optional[str] = None
    finalized: bool = False

class SyllabusCreate(SyllabusBase):
    pass

class SyllabusUpdate(SyllabusBase):
    pass

class SyllabusOut(SyllabusBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True