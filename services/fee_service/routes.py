from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.database import get_db
from . import schemas, service
from . service import *

router = APIRouter(tags=["Fee-Types"])

########################### fee_types ###############################

@router.post("/fee-type/", response_model=schemas.FeeTypeResponse)
def create_fee_type(data: schemas.FeeTypeCreate, db: Session = Depends(get_db)):
    return service.create_fee_type_service(db, data)

@router.get("/fee-type/{fee_type_id}", response_model=schemas.FeeTypeResponse)
def get_fee_type(fee_type_id: int, db: Session = Depends(get_db)):
    fee_type = service.get_fee_type_service(db, fee_type_id)
    if not fee_type:
        raise HTTPException(status_code=404, detail="Fee type not found")
    return fee_type

@router.get("/fee-type/", response_model=list[schemas.FeeTypeResponse])
def get_all_fee_types(db: Session = Depends(get_db)):
    return service.get_all_fee_types_service(db)

@router.put("/fee-type/{fee_type_id}", response_model=schemas.FeeTypeResponse)
def update_fee_type(fee_type_id: int, data: schemas.FeeTypeUpdate, db: Session = Depends(get_db)):
    updated = service.update_fee_type_service(db, fee_type_id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Fee type not found")
    return updated

@router.delete("/fee-type/{fee_type_id}")
def delete_fee_type(fee_type_id: int, db: Session = Depends(get_db)):
    deleted = service.delete_fee_type_service(db, fee_type_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Fee type not found")
    return {"detail": "Fee type deleted successfully"}

############################# fee_collections ###############################

def get_service(db: Session = Depends(get_db)) -> FeeCollectionService:
    return FeeCollectionService(db)

@router.post("/fee-collection/", response_model=schemas.FeeCollectionResponse)
def create_fee(data: schemas.FeeCollectionCreate, service: FeeCollectionService = Depends(get_service)):
    return service.create_fee(data)

@router.get("/fee-collection/{fee_id}", response_model=schemas.FeeCollectionResponse)
def get_fee(fee_id: int, service: FeeCollectionService = Depends(get_service)):
    fee = service.get_fee(fee_id)
    if not fee:
        raise HTTPException(status_code=404, detail="Fee collection not found")
    return fee

@router.get("/fee-collection/", response_model=list[schemas.FeeCollectionResponse])
def get_all_fees(service: FeeCollectionService = Depends(get_service)):
    return service.get_all_fees()

@router.put("/fee-collection/{fee_id}", response_model=schemas.FeeCollectionResponse)
def update_fee(fee_id: int, data: schemas.FeeCollectionUpdate, service: FeeCollectionService = Depends(get_service)):
    fee = service.update_fee(fee_id, data)
    if not fee:
        raise HTTPException(status_code=404, detail="Fee collection not found")
    return fee

@router.delete("/fee-collection/{fee_id}")
def delete_fee(fee_id: int, service: FeeCollectionService = Depends(get_service)):
    fee = service.delete_fee(fee_id)
    if not fee:
        raise HTTPException(status_code=404, detail="Fee collection not found")
    return {"detail": "Deleted successfully"}

############################# fund_expenditure ###############################

@router.get("/fund-expenditure/", response_model=list[schemas.FundExpenditureResponse])
def get_all_expenditures(db: Session = Depends(get_db)):
    return FundExpenditureService(db).list_all()

@router.get("/fund-expenditure/{id}", response_model=schemas.FundExpenditureResponse)
def get_expenditure(id: int, db: Session = Depends(get_db)):
    exp = FundExpenditureService(db).get(id)
    if not exp:
        raise HTTPException(status_code=404, detail="Expenditure not found")
    return exp

@router.post("/fund-expenditure/", response_model=schemas.FundExpenditureResponse)
def create_expenditure(data: schemas.FundExpenditureCreate, db: Session = Depends(get_db)):
    return FundExpenditureService(db).create(data)

@router.put("/fund-expenditure/{id}", response_model=schemas.FundExpenditureResponse)
def update_expenditure(id: int, data: schemas.FundExpenditureUpdate, db: Session = Depends(get_db)):
    updated = FundExpenditureService(db).update(id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Expenditure not found")
    return updated

@router.delete("/fund-expenditure/{id}", response_model=dict)
def delete_expenditure(id: int, db: Session = Depends(get_db)):
    deleted = FundExpenditureService(db).delete(id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Expenditure not found")
    return {"detail": "Expenditure deleted successfully"}

############################## fund_transaction ###############################

@router.get("/fund-transaction/", response_model=list[FundTransactionResponse])
def get_all_transactions(db: Session = Depends(get_db)):
    return FundTransactionService(db).list_all()

@router.get("/fund-transaction/{id}", response_model=FundTransactionResponse)
def get_transaction(id: int, db: Session = Depends(get_db)):
    transaction = FundTransactionService(db).get(id)
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return transaction

@router.post("/fund-transaction/", response_model=FundTransactionResponse)
def create_transaction(data: FundTransactionCreate, db: Session = Depends(get_db)):
    return FundTransactionService(db).create(data)

@router.put("/fund-transaction/{id}", response_model=FundTransactionResponse)
def update_transaction(id: int, data: FundTransactionUpdate, db: Session = Depends(get_db)):
    updated = FundTransactionService(db).update(id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return updated

@router.delete("/fund-transaction/{id}", response_model=dict)
def delete_transaction(id: int, db: Session = Depends(get_db)):
    deleted = FundTransactionService(db).delete(id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return {"detail": "Transaction deleted successfully"}

############################### staff_salary ###############################

@router.get("/staff-salary/", response_model=list[schemas.StaffSalaryOut])
def get_all(db: Session = Depends(get_db)):
    return service.StaffSalaryService(db).get_all_salaries()

@router.get("/staff-salary/{salary_id}", response_model=schemas.StaffSalaryOut)
def get_by_id(salary_id: int, db: Session = Depends(get_db)):
    salary = service.StaffSalaryService(db).get_salary_by_id(salary_id)
    if not salary:
        raise HTTPException(status_code=404, detail="Salary record not found")
    return salary

@router.post("/staff-salary/", response_model=schemas.StaffSalaryOut)
def create(salary: schemas.StaffSalaryCreate, db: Session = Depends(get_db)):
    return service.StaffSalaryService(db).create_salary(salary)

@router.put("/staff-salary/{salary_id}", response_model=schemas.StaffSalaryOut)
def update(salary_id: int, salary: schemas.StaffSalaryUpdate, db: Session = Depends(get_db)):
    updated = service.StaffSalaryService(db).update_salary(salary_id, salary)
    if not updated:
        raise HTTPException(status_code=404, detail="Salary record not found")
    return updated

@router.delete("/staff-salary/{salary_id}")
def delete(salary_id: int, db: Session = Depends(get_db)):
    deleted = service.StaffSalaryService(db).delete_salary(salary_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Salary record not found")
    return {"detail": "Salary record deleted successfully"}