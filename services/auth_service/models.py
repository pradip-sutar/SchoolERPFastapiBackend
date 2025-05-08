
from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func
from db.database import Base
import enum
from sqlalchemy import Enum as SqlEnum

class UserRole(enum.Enum):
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

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String, nullable=True)
    role = Column(SqlEnum(UserRole, nullable=False,values_callable=lambda x: [e.value for e in x]))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())