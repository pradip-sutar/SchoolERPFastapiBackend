from fastapi import APIRouter, Depends, HTTPException,status
from sqlalchemy.orm import Session
from db.database import get_db
from . import schemas, service
from typing import List

router = APIRouter(tags=["Students"])

########################### Student  #######################

@router.post("/students/", response_model=schemas.StudentOut, status_code=status.HTTP_201_CREATED)
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    return service.StudentService(db).create_student(student)

@router.get("/students/{admission_no}", response_model=schemas.StudentOut)
def read_student(admission_no: int, db: Session = Depends(get_db)):
    student = service.StudentService(db).get_student(admission_no)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@router.get("/students/", response_model=List[schemas.StudentOut])
def read_students(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return service.StudentService(db).get_all_students(skip, limit)

@router.put("/students/{admission_no}", response_model=schemas.StudentOut)
def update_student(admission_no: int, student: schemas.StudentCreate, db: Session = Depends(get_db)):
    updated = service.StudentService(db).update_student(admission_no, student)
    if not updated:
        raise HTTPException(status_code=404, detail="Student not found")
    return updated

@router.delete("/students/{admission_no}", response_model=schemas.StudentOut)
def delete_student(admission_no: int, db: Session = Depends(get_db)):
    deleted = service.StudentService(db).delete_student(admission_no)
    if not deleted:
        raise HTTPException(status_code=404, detail="Student not found")
    return deleted

######################## Scholarship  #######################

def get_service(db: Session = Depends(get_db)) -> service.ScholarshipService:
    return service.ScholarshipService(db)

@router.get("/scholarship/", response_model=List[schemas.ScholarshipOut])
def list_all(service: service.ScholarshipService = Depends(get_service)):
    return service.get_all()

@router.get("/scholarship/{id}", response_model=schemas.ScholarshipOut)
def get_one(id: int, service: service.ScholarshipService = Depends(get_service)):
    return service.get_one(id)

@router.post("/scholarship/", response_model=schemas.ScholarshipOut, status_code=status.HTTP_201_CREATED)
def create(data: schemas.ScholarshipCreate, service: service.ScholarshipService = Depends(get_service)):
    return service.create(data)

@router.put("/scholarship/scholarship/{id}", response_model=schemas.ScholarshipOut)
def update(id: int, data: schemas.ScholarshipUpdate, service: service.ScholarshipService = Depends(get_service)):
    return service.update(id, data)

@router.delete("/scholarship/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(id: int, service: service.ScholarshipService = Depends(get_service)):
    service.delete(id)

######################### Parent  #######################

def get_service(db: Session = Depends(get_db)) -> service.ParentService:
    return service.ParentService(db)

@router.get("/parent/", response_model=List[schemas.ParentOut])
def list_all(service: service.ParentService = Depends(get_service)):
    return service.get_all()

@router.get("/parent/{id}", response_model=schemas.ParentOut)
def get_one(id: int, service: service.ParentService = Depends(get_service)):
    return service.get_one(id)

@router.post("/parent/", response_model=schemas.ParentOut, status_code=status.HTTP_201_CREATED)
def create(data: schemas.ParentCreate, service: service.ParentService = Depends(get_service)):
    return service.create(data)

@router.put("/parent/{id}", response_model=schemas.ParentOut)
def update(id: int, data: schemas.ParentUpdate, service: service.ParentService = Depends(get_service)):
    return service.update(id, data)

@router.delete("/parent/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(id: int, service: service.ParentService = Depends(get_service)):
    service.delete(id)

########################## Club Memberships  #######################

def get_service(db: Session = Depends(get_db)) -> service.ClubMembershipService:
    return service.ClubMembershipService(db)

@router.get("/club-membership/", response_model=List[schemas.ClubMembershipOut])
def list_all(service: service.ClubMembershipService = Depends(get_service)):
    return service.get_all()

@router.get("/club-membership/{id}", response_model=schemas.ClubMembershipOut)
def get_one(id: int, service: service.ClubMembershipService = Depends(get_service)):
    return service.get_one(id)

@router.post("/club-membership/", response_model=schemas.ClubMembershipOut, status_code=status.HTTP_201_CREATED)
def create(data: schemas.ClubMembershipCreate, service: service.ClubMembershipService = Depends(get_service)):
    return service.create(data)

@router.put("/club-membership/{id}", response_model=schemas.ClubMembershipOut)
def update(id: int, data: schemas.ClubMembershipUpdate, service: service.ClubMembershipService = Depends(get_service)):
    return service.update(id, data)

@router.delete("/club-membership/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(id: int, service: service.ClubMembershipService = Depends(get_service)):
    service.delete(id)