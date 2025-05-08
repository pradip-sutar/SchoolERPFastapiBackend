from pydantic import BaseModel
from datetime import datetime,date
from typing import Optional
from . import schemas

############################### fee_types ###############################

class FeeTypeBase(BaseModel):
    fee_name: str

class FeeTypeCreate(FeeTypeBase):
    pass

class FeeTypeUpdate(FeeTypeBase):
    pass

class FeeTypeResponse(FeeTypeBase):
    id: int
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

############################### fee_collections ###############################

class FeeCollectionBase(BaseModel):
    student_id: int
    fee_type_id: Optional[int]
    academic_year_id: Optional[int]
    stream_id: Optional[int]
    total_amount: float
    amount_paid: float
    penalty: float = 0.0
    payment_date: date
    payment_mode: str
    receipt_no: str
    remark: Optional[str]

class FeeCollectionCreate(FeeCollectionBase):
    pass

class FeeCollectionUpdate(FeeCollectionBase):
    pass

class FeeCollectionResponse(FeeCollectionBase):
    id: int
    remaining_amount: float
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

############################### fund_expenditure ###############################

class FundExpenditureBase(BaseModel):
    fund_id: int
    purpose: str
    amount_spent: float
    spend_date: date
    spent_by: Optional[str] = None
    remark: Optional[str] = None

class FundExpenditureCreate(FundExpenditureBase):
    pass

class FundExpenditureUpdate(BaseModel):
    purpose: Optional[str]
    amount_spent: Optional[float]
    spend_date: Optional[date]
    spent_by: Optional[str]
    remark: Optional[str]

class FundExpenditureResponse(FundExpenditureBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

################################ fund_transaction ###############################

class FundTransactionBase(BaseModel):
    fund_id: int
    transaction_type: str  # 'Credit' or 'Debit'
    amount: float
    remark: Optional[str] = None

class FundTransactionCreate(FundTransactionBase):
    pass

class FundTransactionUpdate(BaseModel):
    transaction_type: Optional[str]  # 'Credit' or 'Debit'
    amount: Optional[float]
    remark: Optional[str]

class FundTransactionResponse(FundTransactionBase):
    id: int
    transaction_date: datetime
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

################################ staff_salary ###############################

class StaffSalaryBase(BaseModel):
    teacher_id: Optional[int] = None
    non_teaching_staff_id: Optional[int] = None
    salary_month: str
    basic_salary: float
    allowances: Optional[float] = 0.0
    deductions: Optional[float] = 0.0
    net_salary: float
    payment_status: Optional[str] = "Unpaid"
    payment_date: Optional[date] = None
    remark: Optional[str] = None

class StaffSalaryCreate(StaffSalaryBase):
    pass

class StaffSalaryUpdate(StaffSalaryBase):
    pass

class StaffSalaryOut(StaffSalaryBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True