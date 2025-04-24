# teacher_service/routes.py
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date
import os, shutil
from db.database import get_db
from . import schemas, service

router = APIRouter(tags=["Teacher"])

UPLOAD_DIR = "media/teachers"
os.makedirs(UPLOAD_DIR, exist_ok=True)

def save_file(file: Optional[UploadFile], filename_prefix: str) -> Optional[str]:
    if file:
        ext = file.filename.split('.')[-1]
        filename = f"{filename_prefix}_{file.filename}"
        file_path = os.path.join(UPLOAD_DIR, filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        return file_path
    return None
@router.post("/teachers/", response_model=schemas.TeacherOut)
def create_teacher(teacher: schemas.TeacherCreate, db: Session = Depends(get_db)):
    return service.create_teacher_service(db, teacher)

@router.get("/teachers/", response_model=list[schemas.TeacherOut])
def get_teachers(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return service.read_all_teachers_service(db, skip, limit)

@router.get("/teachers/{teacher_id}", response_model=schemas.TeacherOut)
def get_teacher(teacher_id: int, db: Session = Depends(get_db)):
    teacher = service.read_teacher_service(db, teacher_id)
    if not teacher:
        raise HTTPException(status_code=404, detail="Teacher not found")
    return teacher

@router.put("/teachers/{teacher_id}", response_model=schemas.TeacherOut)  # Or your existing response schema
def update_teacher(teacher_id: int, teacher_data: schemas.TeacherUpdate, db: Session = Depends(get_db)):
    updated_teacher = service.update_teacher_service(db, teacher_id, teacher_data)
    if not updated_teacher:
        raise HTTPException(status_code=404, detail="Teacher not found")
    return updated_teacher

@router.delete("/teachers/{teacher_id}", response_model=schemas.TeacherOut)
def delete_teacher(teacher_id: int, db: Session = Depends(get_db)):
    teacher = service.delete_teacher_service(db, teacher_id)
    if not teacher:
        raise HTTPException(status_code=404, detail="Teacher not found")
    return teacher

@router.post("/staff/", response_model=schemas.NonTeachingStaffOut)
def create_staff(staff: schemas.NonTeachingStaffCreate, db: Session = Depends(get_db)):
    return service.create_staff_service(db, staff)


@router.get("/staff/{staff_id}", response_model=schemas.NonTeachingStaffOut)
def get_staff(staff_id: int, db: Session = Depends(get_db)):
    db_staff = service.get_staff_service(db, staff_id)
    if not db_staff:
        raise HTTPException(status_code=404, detail="Staff not found")
    return db_staff


@router.get("/staff/", response_model=List[schemas.NonTeachingStaffOut])
def get_all_staff(db: Session = Depends(get_db)):
    return service.get_all_staff_service(db)


@router.put("/staff/{staff_id}", response_model=schemas.NonTeachingStaffOut)
def update_staff(staff_id: int, staff: schemas.NonTeachingStaffUpdate, db: Session = Depends(get_db)):
    updated = service.update_staff_service(db, staff_id, staff)
    if not updated:
        raise HTTPException(status_code=404, detail="Staff not found")
    return updated


@router.delete("/staff/{staff_id}", response_model=schemas.NonTeachingStaffOut)
def delete_staff(staff_id: int, db: Session = Depends(get_db)):
    deleted = service.delete_staff_service(db, staff_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Staff not found")
    return deleted