from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.database import get_db
from . import crud, schemas

router = APIRouter(tags=["Students"])

@router.post("/students/", response_model=schemas.Student)
def create(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    return crud.create_student(db, student)

@router.get("/students/", response_model=list[schemas.Student])
def read_all(db: Session = Depends(get_db)):
    return crud.get_students(db)

@router.get("/students/{student_id}", response_model=schemas.Student)
def read(student_id: int, db: Session = Depends(get_db)):
    db_student = crud.get_student(db, student_id)
    if db_student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return db_student

@router.put("/students/{student_id}", response_model=schemas.Student)
def update(student_id: int, student: schemas.StudentCreate, db: Session = Depends(get_db)):
    return crud.update_student(db, student_id, student)

@router.delete("/students/{student_id}")
def delete(student_id: int, db: Session = Depends(get_db)):
    crud.delete_student(db, student_id)
    return {"detail": "Student deleted"}
