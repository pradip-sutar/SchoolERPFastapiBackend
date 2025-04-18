from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.database import get_db
from . import crud, schemas
from . import models
from sqlalchemy.orm import joinedload
from typing import List

router = APIRouter(tags=["Students"])


@router.post("/students/", response_model=schemas.StudentOut)
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    return crud.create_student(db, student)


@router.get("/students/{admission_no}", response_model=schemas.StudentOut)
def get_student(admission_no: int, db: Session = Depends(get_db)):
    return crud.get_student(db, admission_no)


@router.get("/students/", response_model=list[schemas.StudentOut])
def get_all_students(db: Session = Depends(get_db)):
    return crud.get_all_students(db)


@router.delete("/students/{admission_no}")
def delete_student(admission_no: int, db: Session = Depends(get_db)):
    return crud.delete_student(db, admission_no)

######################## Scholarship  #######################

@router.post("/scholarship/", response_model=schemas.ScholarshipOut)
def create_scholarship(data: schemas.ScholarshipCreate, db: Session = Depends(get_db)):
    # Check if student exists
    student = db.query(models.Student).filter(models.Student.admission_no == data.admission_no).first()
    if not student:
        raise HTTPException(status_code=400, detail="Enter valid admission_no. Student does not exist.")

    return crud.create_scholarship(db, data)

@router.get("/scholarship/", response_model=list[schemas.ScholarshipOut])
def read_scholarships(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return crud.get_scholarships(db, skip, limit)

@router.get("/scholarship/{scholarship_id}", response_model=schemas.ScholarshipOut)
def read_scholarship(scholarship_id: int, db: Session = Depends(get_db)):
    result = crud.get_scholarship(db, scholarship_id)
    if not result:
        raise HTTPException(status_code=404, detail="Scholarship not found")
    return result

@router.put("/scholarship/{scholarship_id}", response_model=schemas.ScholarshipOut)
def update_scholarship(scholarship_id: int, data: schemas.ScholarshipUpdate, db: Session = Depends(get_db)):
    updated = crud.update_scholarship(db, scholarship_id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Scholarship not found")
    return updated

@router.delete("/scholarship/{scholarship_id}")
def delete_scholarship(scholarship_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_scholarship(db, scholarship_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Scholarship not found")
    return {"detail": "Scholarship deleted"}

######################### Parent  #######################

@router.post("/parents/", response_model=schemas.ParentOut)
def create_parent_route(parent: schemas.ParentCreate, db: Session = Depends(get_db)):
    return crud.create_parent(db, parent)

@router.get("/parents/", response_model=List[schemas.ParentOut])
def get_all_parents_route(db: Session = Depends(get_db)):
    return crud.get_all_parents(db)

@router.get("/parents/{parent_id}", response_model=schemas.ParentOut)
def get_parent_by_id_route(parent_id: int, db: Session = Depends(get_db)):
    return crud.get_parent_by_id(db, parent_id)

@router.put("/parents/{parent_id}", response_model=schemas.ParentOut)
def update_parent_route(parent_id: int, update_data: schemas.ParentUpdate, db: Session = Depends(get_db)):
    return crud.update_parent(db, parent_id, update_data)

@router.delete("/parents/{parent_id}")
def delete_parent_route(parent_id: int, db: Session = Depends(get_db)):
    return crud.delete_parent(db, parent_id)

########################## Club Memberships  #######################

@router.post("/club_members/", response_model=schemas.ClubMembershipOut)
def create_club_membership(data: schemas.ClubMembershipCreate, db: Session = Depends(get_db)):
    return crud.create_membership(db, data)

@router.get("/club_members/", response_model=List[schemas.ClubMembershipOut])
def get_all_club_memberships(db: Session = Depends(get_db)):
    return crud.get_all_memberships(db)

@router.get("/club_members/{membership_id}", response_model=schemas.ClubMembershipOut)
def get_club_membership(membership_id: int, db: Session = Depends(get_db)):
    return crud.get_membership(db, membership_id)

@router.put("/club_members/{membership_id}", response_model=schemas.ClubMembershipOut)
def update_club_membership(membership_id: int, updates: schemas.ClubMembershipUpdate, db: Session = Depends(get_db)):
    return crud.update_membership(db, membership_id, updates)

@router.delete("/club_members/{membership_id}")
def delete_club_membership(membership_id: int, db: Session = Depends(get_db)):
    return crud.delete_membership(db, membership_id)