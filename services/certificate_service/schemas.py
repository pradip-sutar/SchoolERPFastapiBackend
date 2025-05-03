from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from enum import Enum

class CertificateTemplateBase(BaseModel):
    name: str
    description: Optional[str] = None
    content: str

class CertificateTemplateCreate(CertificateTemplateBase):
    pass

class CertificateTemplateUpdate(BaseModel):
    name: Optional[str]
    description: Optional[str]
    content: Optional[str]

class CertificateTemplateOut(CertificateTemplateBase):
    id: int
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

################################# certificate ##################################

class CertificateBase(BaseModel):
    template_id: int
    student_id: int
    course_id: int
    issued_by: str
    file_path: Optional[str] = None

class CertificateCreate(CertificateBase):
    pass

class CertificateUpdate(BaseModel):
    template_id: Optional[int] = None
    student_id: Optional[int] = None
    course_id: Optional[int] = None
    issued_by: Optional[str] = None
    file_path: Optional[str] = None

class CertificateOut(CertificateBase):
    id: int
    issued_date: datetime

    class Config:
        from_attributes = True

################################## certificate request #############################

class RequestStatus(str, Enum):
    pending = "pending"
    approved = "approved"
    rejected = "rejected"

class CertificateRequestBase(BaseModel):
    student_id: int
    certificate_template_id: int
    request_reason: str

class CertificateRequestCreate(CertificateRequestBase):
    pass

class CertificateRequestUpdate(BaseModel):
    status: RequestStatus

class CertificateRequestOut(CertificateRequestBase):
    id: int
    status: RequestStatus
    requested_on: datetime

    class Config:
        from_attributes = True

###################################### certificate verification #############################

class CertificateVerificationBase(BaseModel):
    certificate_id: int
    verified_by: str

class CertificateVerificationCreate(CertificateVerificationBase):
    pass

class CertificateVerificationOut(CertificateVerificationBase):
    id: int
    verified_at: datetime

    class Config:
        from_attributes = True