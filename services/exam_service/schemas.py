from pydantic import BaseModel
from typing import Optional
from datetime import datetime

################################### Invigilators ###############################

class InvigilatorBase(BaseModel):
    exam_id: int
    teacher_id: int
    room_id: int
    duty_status: Optional[str] = "assigned"

class InvigilatorCreate(InvigilatorBase):
    pass

class InvigilatorUpdate(BaseModel):
    exam_id: Optional[int]
    teacher_id: Optional[int]
    room_id: Optional[int]
    duty_status: Optional[str]

class InvigilatorOut(InvigilatorBase):
    id: int

    class Config:
        from_attributes = True

################################## Hall Ticket ################################

class HallTicketBase(BaseModel):
    student_id: int 
    exam_id: int
    hall_ticket_no: str
    status: str = "issued"

class HallTicketCreate(HallTicketBase):
    pass

class HallTicketUpdate(BaseModel):
    hall_ticket_no: str | None = None
    status: str | None = None

class HallTicketOut(HallTicketBase):
    id: int
    issue_date: datetime

    class Config:
        from_attributes = True

################################# Mark ##############################

class MarkBase(BaseModel):
    student_id: int
    exam_id: int
    subject_id: int
    marks_obtained: float
    max_marks: float
    grade: str
    status: str  # pass/fail


class MarkCreate(MarkBase):
    pass


class MarkUpdate(MarkBase):
    marks_obtained:float
    max_marks: float
    grade: str
    status: str


class MarkOut(MarkBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

######################### result #####################################

class ResultBase(BaseModel):
    student_id: int
    exam_id: int
    total_marks: float
    max_marks: float
    percentage: float
    grade: str
    status: str

class ResultCreate(ResultBase):
    pass

class ResultUpdate(ResultBase):
    pass

class ResultOut(ResultBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

################################# question Bank ###############################


class QuestionBankBase(BaseModel):
    question_text: str
    question_type: str
    difficulty_level: str
    correct_answer: str
    options: Optional[str] = None  # Options in JSON or comma-separated string format
    answer_explanation: Optional[str] = None
    subject_id: Optional[int] = None
    teacher_id: Optional[int] = None
    exam_type: Optional[str] = None

class QuestionBankCreate(QuestionBankBase):
    pass

class QuestionBankUpdate(QuestionBankBase):
    pass

class QuestionBank(QuestionBankBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    class Config:
        from_attributes = True