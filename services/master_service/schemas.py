from pydantic import BaseModel,EmailStr, HttpUrl
from datetime import datetime,date
from .enums import StreamEnum
from typing import Optional ,Literal ,Dict
from typing import List
from datetime import date, time
import json

##################### vehicle #########################
class VehicleBase(BaseModel):
    vehicle_regd_no: str
    vehicle_no: str
    seating_capacity: int

class VehicleCreate(VehicleBase):
    pass

class VehicleOut(VehicleBase):
    id: int
    date_added: datetime
    class Config:
        from_attributes = True
##################### Courses #########################

class CourseBase(BaseModel):
    stream: StreamEnum
    total_strength: int
    duration_years: int

class CourseCreate(CourseBase):
    pass

class CourseUpdate(CourseBase):
    pass
class CourseOut(CourseBase):
    id: int
    class Config:
        orm_mode = True

# class CourseInDBBase(CourseBase): #  its working for only course
#     id: int

#     class Config:
#         from_attributes = True

# class Course(CourseInDBBase):
#     pass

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
        orm_mode = True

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

#################### Holiday & Calende ##########################

class HolidayDateBase(BaseModel):
    date: date

class HolidayDateCreate(HolidayDateBase):
    pass

class HolidayDateInDBBase(HolidayDateBase):
    id: int

    class Config:
        from_attributes = True

class HolidayCalendarBase(BaseModel):
    holiday_name: str
    holiday_type: str

class HolidayCalendarCreate(HolidayCalendarBase):
    holidays: List[HolidayDateCreate]

class HolidayCalendarInDBBase(HolidayCalendarBase):
    id: int
    holidays: List[HolidayDateInDBBase]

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


################# Archived Academic Year ######################


class ArchivedDataBase(BaseModel):
    archived_academic_year: str
    archived_year: int
    reason: Optional[str] = None
    status: Optional[str] = "archived"

class ArchivedDataCreate(ArchivedDataBase):
    pass

class ArchivedDataUpdate(ArchivedDataBase):
    pass

class ArchivedDataOut(ArchivedDataBase):
    id: int
    archived_on: datetime
    class Config:
        from_attributes = True

########################## Academic Year ######################


class AcademicYearBase(BaseModel):
    archiveddata_id: Optional[int] = None
    academic_year: str
    start_date: date
    end_date: date
    is_active: bool = False
    is_archived: bool = False

class AcademicYearCreate(AcademicYearBase):
    pass

class AcademicYearUpdate(AcademicYearBase):
    pass

class AcademicYearOut(AcademicYearBase):
    id: int

    class Config:
        from_attributes = True

#################### class #################


class ClassBase(BaseModel):
    course_id: int
    year_id: int
    class_name: str
    description: Optional[str] = None

class ClassCreate(ClassBase):
    pass

class ClassUpdate(ClassBase):
    pass

class ClassOut(ClassBase):
    id: int
    class Config:
        from_attributes = True

####################### Section #######################


class SectionBase(BaseModel):
    class_id: int
    name: str
    strength: Optional[int] = 0

class SectionCreate(SectionBase):
    pass

class SectionUpdate(SectionBase):
    pass

class SectionOut(SectionBase):
    id: int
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