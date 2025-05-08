from pydantic import BaseModel, EmailStr,Field
from enum import Enum
from typing import Optional,Annotated

class UserRole(str, Enum):
    super_admin = "Super Admin"
    admin = "Admin"
    office_staff = "Office Staff"
    collection_staff = "Collection Staff"
    exam_coordinator = "Exam Coordinator"
    admission = "Admission & Readmission"
    activity_incharge = "Extracurricular Activity In-charge"
    teaching_staff = "Teaching Staff"
    student = "Student"
    parent = "Parent"
    expense_manager = "Expense / Purchase"
    inventory_manager = "Inventory Manager"

class UserCreate(BaseModel):
    email: EmailStr
    password: Annotated[str, Field(min_length=8)]
    full_name: Optional[str]
    role: UserRole

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str
    user_name: str
    role: UserRole

class UserOut(BaseModel):
    id: int
    email: EmailStr
    full_name: Optional[str]
    role: UserRole

    class Config:
        from_attributes = True

#################################### password reset ####################################

class ForgotPasswordRequest(BaseModel):
    email: EmailStr

class ResetPasswordRequest(BaseModel):
    token: str
    new_password: Annotated[str, Field(min_length=8)]
