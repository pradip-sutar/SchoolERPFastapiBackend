from pydantic import BaseModel
from datetime import date, datetime,time
from typing import Optional
from enum import Enum

################################## Student Attendance ###############################

class StudentAttendanceBase(BaseModel):
    student_id: int
    subject_id: Optional[int] = None
    period_id: Optional[int] = None
    teacher_id: Optional[int] = None
    date: date
    status: str
    remark: Optional[str] = None

class StudentAttendanceCreate(StudentAttendanceBase):
    pass

class StudentAttendanceUpdate(StudentAttendanceBase):
    pass

class StudentAttendanceOut(StudentAttendanceBase):
    id: int
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

################################## Student Leave ###############################

class StudentLeaveRequestBase(BaseModel):
    student_id: int
    leave_type: str
    start_date: date
    end_date: date
    reason: Optional[str] = None

class StudentLeaveRequestCreate(StudentLeaveRequestBase):
    pass

class StudentLeaveRequestUpdate(BaseModel):
    leave_type: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    reason: Optional[str] = None
    status: Optional[str] = None

class StudentLeaveRequestOut(StudentLeaveRequestBase):
    id: int
    status: str

    class Config:
        from_attributes = True

###################################### staff attendance ###############################

class StaffAttendanceBase(BaseModel):
    staff_type: str
    staff_id: int
    name: str
    date: date
    status: str
    check_in: time | None = None
    check_out: time | None = None

class StaffAttendanceCreate(StaffAttendanceBase):
    pass

class StaffAttendanceUpdate(BaseModel):
    status: str | None = None
    check_in: time | None = None
    check_out: time | None = None

class StaffAttendanceOut(StaffAttendanceBase):
    id: int

    class Config:
        from_attributes = True

####################################### staff leave ###############################

class StaffTypeEnum(str, Enum):
    teacher = "teacher"
    non_teaching = "non_teaching"

class LeaveStatusEnum(str, Enum):
    pending = "Pending"
    approved = "Approved"
    rejected = "Rejected"

class StaffLeaveRequestBase(BaseModel):
    staff_type: StaffTypeEnum
    staff_id: int
    name: str
    leave_type: str
    from_date: date
    to_date: date
    reason: Optional[str] = None

class StaffLeaveRequestCreate(StaffLeaveRequestBase):
    pass

class StaffLeaveRequestUpdate(BaseModel):
    status: Optional[LeaveStatusEnum] = None

class StaffLeaveRequestOut(StaffLeaveRequestBase):
    id: int
    status: LeaveStatusEnum

    class Config:
        from_attributes = True