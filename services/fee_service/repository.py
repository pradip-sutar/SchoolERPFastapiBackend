from sqlalchemy.orm import Session
from .models import FeeType
from .schemas import *
from . import models, schemas

########################## fee_types ###############################

def create_fee_type(db: Session, data: FeeTypeCreate):
    fee_type = FeeType(**data.dict())
    db.add(fee_type)
    db.commit()
    db.refresh(fee_type)
    return fee_type

def get_fee_type(db: Session, fee_type_id: int):
    return db.query(FeeType).filter(FeeType.id == fee_type_id).first()

def get_all_fee_types(db: Session):
    return db.query(FeeType).all()

def update_fee_type(db: Session, fee_type_id: int, data: FeeTypeUpdate):
    fee_type = get_fee_type(db, fee_type_id)
    if fee_type:
        for key, value in data.dict().items():
            setattr(fee_type, key, value)
        db.commit()
        db.refresh(fee_type)
    return fee_type

def delete_fee_type(db: Session, fee_type_id: int):
    fee_type = get_fee_type(db, fee_type_id)
    if fee_type:
        db.delete(fee_type)
        db.commit()
    return fee_type

###################################### fee_collections ###############################

class FeeCollectionRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, data: schemas.FeeCollectionCreate):
        remaining = data.total_amount + data.penalty - data.amount_paid
        fee = models.FeeCollection(**data.dict(), remaining_amount=remaining)
        self.db.add(fee)
        self.db.commit()
        self.db.refresh(fee)
        return fee

    def get_by_id(self, fee_id: int):
        return self.db.query(models.FeeCollection).filter(models.FeeCollection.id == fee_id).first()

    def get_all(self):
        return self.db.query(models.FeeCollection).all()

    def update(self, fee_id: int, data: schemas.FeeCollectionUpdate):
        fee = self.get_by_id(fee_id)
        if fee:
            for field, value in data.dict().items():
                setattr(fee, field, value)
            fee.remaining_amount = fee.total_amount + fee.penalty - fee.amount_paid
            self.db.commit()
            self.db.refresh(fee)
        return fee

    def delete(self, fee_id: int):
        fee = self.get_by_id(fee_id)
        if fee:
            self.db.delete(fee)
            self.db.commit()
        return fee

############################# fund_expenditure ###############################

class FundExpenditureRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.FundExpenditure).all()

    def get_by_id(self, id: int):
        return self.db.query(models.FundExpenditure).filter(models.FundExpenditure.id == id).first()

    def create(self, expenditure: schemas.FundExpenditureCreate):
        db_obj = models.FundExpenditure(**expenditure.dict())
        self.db.add(db_obj)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def update(self, id: int, updates: schemas.FundExpenditureUpdate):
        db_obj = self.get_by_id(id)
        if not db_obj:
            return None
        for key, value in updates.dict(exclude_unset=True).items():
            setattr(db_obj, key, value)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def delete(self, id: int):
        db_obj = self.get_by_id(id)
        if db_obj:
            self.db.delete(db_obj)
            self.db.commit()
        return db_obj
    
############################### fund_transaction ###############################

class FundTransactionRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.FundTransaction).all()

    def get_by_id(self, id: int):
        return self.db.query(models.FundTransaction).filter(models.FundTransaction.id == id).first()

    def create(self, transaction: schemas.FundTransactionCreate):
        db_obj = models.FundTransaction(**transaction.dict())
        self.db.add(db_obj)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def update(self, id: int, updates: schemas.FundTransactionUpdate):
        db_obj = self.get_by_id(id)
        if not db_obj:
            return None
        for key, value in updates.dict(exclude_unset=True).items():
            setattr(db_obj, key, value)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def delete(self, id: int):
        db_obj = self.get_by_id(id)
        if db_obj:
            self.db.delete(db_obj)
            self.db.commit()
        return db_obj
    
############################# staff_salary ###############################

class StaffSalaryRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.StaffSalary).all()

    def get_by_id(self, salary_id: int):
        return self.db.query(models.StaffSalary).filter(models.StaffSalary.id == salary_id).first()

    def create(self, salary: schemas.StaffSalaryCreate):
        db_salary = models.StaffSalary(**salary.dict())
        self.db.add(db_salary)
        self.db.commit()
        self.db.refresh(db_salary)
        return db_salary

    def update(self, salary_id: int, salary_data: schemas.StaffSalaryUpdate):
        db_salary = self.get_by_id(salary_id)
        if db_salary:
            for key, value in salary_data.dict(exclude_unset=True).items():
                setattr(db_salary, key, value)
            self.db.commit()
            self.db.refresh(db_salary)
        return db_salary

    def delete(self, salary_id: int):
        db_salary = self.get_by_id(salary_id)
        if db_salary:
            self.db.delete(db_salary)
            self.db.commit()
        return db_salary