from sqlalchemy import Column, Integer, String, DateTime, func,ForeignKey,Float, Date
from db.database import Base
from sqlalchemy.orm import relationship

############################## fee_types ###############################

class FeeType(Base):
    __tablename__ = "fee_types"

    id = Column(Integer, primary_key=True, index=True)
    fee_name = Column(String(100), nullable=False, unique=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    fee_collections = relationship("FeeCollection", back_populates="fee_type")

################################### fee_collections ###################################

class FeeCollection(Base):
    __tablename__ = "fee_collections"

    id = Column(Integer, primary_key=True, index=True)

    # Foreign Keys
    student_id = Column(Integer, ForeignKey("students.admission_no", ondelete="CASCADE"), nullable=False)
    fee_type_id = Column(Integer, ForeignKey("fee_types.id", ondelete="SET NULL"), nullable=True)
    academic_year_id = Column(Integer, ForeignKey("academic_years.id", ondelete="SET NULL"), nullable=True)
    stream_id = Column(Integer, ForeignKey("streams.id", ondelete="SET NULL"), nullable=True)

    # Fee details
    total_amount = Column(Float, nullable=False)
    amount_paid = Column(Float, nullable=False)
    penalty = Column(Float, default=0.0)
    remaining_amount = Column(Float, nullable=False)

    payment_date = Column(Date, nullable=False)
    payment_mode = Column(String(50), nullable=False)  # Cash, UPI, Bank, etc.
    receipt_no = Column(String(100), unique=True, nullable=False)
    remark = Column(String(255), nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    students = relationship("Student", back_populates="fee_collections")
    fee_type = relationship("FeeType", back_populates="fee_collections")
    academic_year = relationship("AcademicYear", back_populates="fee_collections")
    stream = relationship("Stream", back_populates="fee_collections")

    expenditures = relationship("FundExpenditure", back_populates="fund")
    transactions = relationship("FundTransaction", back_populates="fund")  

##################### fund_expenditure #######################

class FundExpenditure(Base):
    __tablename__ = "fund_expenditure"

    id = Column(Integer, primary_key=True, index=True)
    
    fund_id = Column(Integer, ForeignKey("fee_collections.id", ondelete="CASCADE"), nullable=False)
    purpose = Column(String(255), nullable=False)
    amount_spent = Column(Float, nullable=False)
    spend_date = Column(Date, nullable=False)
    spent_by = Column(String(100), nullable=True)  # person/department
    remark = Column(String(255), nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Optional relationship
    fund = relationship("FeeCollection", back_populates="expenditures") 
    transactions = relationship("FundTransaction", back_populates="expenditure")  # One

###################### fund_transactions #######################

class FundTransaction(Base):
    __tablename__ = "fund_transactions"

    id = Column(Integer, primary_key=True, index=True)
    
    # Foreign Keys
    fund_id = Column(Integer, ForeignKey("fee_collections.id", ondelete="CASCADE"), nullable=False)
    expenditure_id = Column(Integer, ForeignKey("fund_expenditure.id", ondelete="CASCADE"), nullable=True)  # Nullable in case it's an incoming transaction
    
    # Transaction details
    transaction_type = Column(String(50), nullable=False)  # 'Credit' or 'Debit'
    amount = Column(Float, nullable=False)
    transaction_date = Column(DateTime(timezone=True), server_default=func.now())
    remark = Column(String(255), nullable=True)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    fund = relationship("FeeCollection", back_populates="transactions")
    expenditure = relationship("FundExpenditure", back_populates="transactions")

####################### staff salary #######################

class StaffSalary(Base):
    __tablename__ = "staff_salaries"

    id = Column(Integer, primary_key=True, index=True)

    teacher_id = Column(Integer, ForeignKey("teachers.id", ondelete="CASCADE"), nullable=True)
    non_teaching_staff_id = Column(Integer, ForeignKey("non_teaching_staff.id", ondelete="CASCADE"), nullable=True)

    salary_month = Column(String(20), nullable=False)  # e.g., "April-2025"
    basic_salary = Column(Float, nullable=False)
    allowances = Column(Float, default=0.0)
    deductions = Column(Float, default=0.0)
    net_salary = Column(Float, nullable=False)
    payment_status = Column(String(20), default="Unpaid")
    payment_date = Column(Date, nullable=True)

    remark = Column(String(255), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    teacher = relationship("Teacher", back_populates="salaries")
    non_teaching_staff = relationship("NonTeachingStaff", back_populates="salaries")
