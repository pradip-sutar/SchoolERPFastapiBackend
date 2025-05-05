from sqlalchemy.orm import Session
from . import repository, schemas
from .service import *
from .repository import *

def create_fee_type_service(db: Session, data: schemas.FeeTypeCreate):
    return repository.create_fee_type(db, data)

def get_fee_type_service(db: Session, fee_type_id: int):
    return repository.get_fee_type(db, fee_type_id)

def get_all_fee_types_service(db: Session):
    return repository.get_all_fee_types(db)

def update_fee_type_service(db: Session, fee_type_id: int, data: schemas.FeeTypeUpdate):
    return repository.update_fee_type(db, fee_type_id, data)

def delete_fee_type_service(db: Session, fee_type_id: int):
    return repository.delete_fee_type(db, fee_type_id)

####################################### fee_collections ###############################

class FeeCollectionService:
    def __init__(self, db: Session):
        self.repo = FeeCollectionRepository(db)

    def create_fee(self, data: schemas.FeeCollectionCreate):
        return self.repo.create(data)

    def get_fee(self, fee_id: int):
        return self.repo.get_by_id(fee_id)

    def get_all_fees(self):
        return self.repo.get_all()

    def update_fee(self, fee_id: int, data: schemas.FeeCollectionUpdate):
        return self.repo.update(fee_id, data)

    def delete_fee(self, fee_id: int):
        return self.repo.delete(fee_id)

############################# fund_expenditure ###############################

class FundExpenditureService:
    def __init__(self, db: Session):
        self.repo = FundExpenditureRepository(db)

    def list_all(self):
        return self.repo.get_all()

    def get(self, id: int):
        return self.repo.get_by_id(id)

    def create(self, data: schemas.FundExpenditureCreate):
        return self.repo.create(data)

    def update(self, id: int, data: schemas.FundExpenditureUpdate):
        return self.repo.update(id, data)

    def delete(self, id: int):
        return self.repo.delete(id)
    
####################################### fund_transaction ###############################

class FundTransactionService:
    def __init__(self, db: Session):
        self.repo = FundTransactionRepository(db)

    def list_all(self):
        return self.repo.get_all()

    def get(self, id: int):
        return self.repo.get_by_id(id)

    def create(self, data: FundTransactionCreate):
        return self.repo.create(data)

    def update(self, id: int, data: FundTransactionUpdate):
        return self.repo.update(id, data)

    def delete(self, id: int):
        return self.repo.delete(id)
    
######################################### staff_salary ###############################

class StaffSalaryService:
    def __init__(self, db: Session):
        self.repo = StaffSalaryRepository(db)

    def get_all_salaries(self):
        return self.repo.get_all()

    def get_salary_by_id(self, salary_id: int):
        return self.repo.get_by_id(salary_id)

    def create_salary(self, salary: schemas.StaffSalaryCreate):
        return self.repo.create(salary)

    def update_salary(self, salary_id: int, salary: schemas.StaffSalaryUpdate):
        return self.repo.update(salary_id, salary)

    def delete_salary(self, salary_id: int):
        return self.repo.delete(salary_id)