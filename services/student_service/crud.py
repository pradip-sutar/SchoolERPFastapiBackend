from sqlalchemy.orm import Session
from . import models, schemas
from sqlalchemy.orm import joinedload
from fastapi import HTTPException, status



def create_student(db: Session, student: schemas.StudentCreate):
    db_student = models.Student(**student.dict())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

def get_students(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Student).offset(skip).limit(limit).all()

def get_student(db: Session, student_id: int):
    return db.query(models.Student).filter(models.Student.admission_no == student_id).first()

def update_student(db: Session, student_id: int, student: schemas.StudentCreate):
    db_student = db.query(models.Student).filter(models.Student.admission_no == student_id).first()
    if db_student:
        for key, value in student.dict().items():
            setattr(db_student, key, value)
        db.commit()
        db.refresh(db_student)
    return db_student

def delete_student(db: Session, student_id: int):
    db_student = db.query(models.Student).filter(models.Student.admission_no == student_id).first()
    if db_student:
        db.delete(db_student)
        db.commit()
    return db_student

##################### Scholarship  #######################


# Create
def create_scholarship(db: Session, data: schemas.ScholarshipCreate):
    scholarship = models.Scholarship(**data.dict())
    db.add(scholarship)
    db.commit()
    db.refresh(scholarship)
    db.refresh(scholarship.students)
    return scholarship


#Read All
def get_scholarships(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.Scholarship).offset(skip).limit(limit).all()


# Read One
def get_scholarship(db: Session, scholarship_id: int):
    return db.query(models.Scholarship).filter(models.Scholarship.id == scholarship_id).first()


# Update
def update_scholarship(db: Session, scholarship_id: int, data: schemas.ScholarshipUpdate):
    scholarship = get_scholarship(db, scholarship_id)
    if not scholarship:
        return None
    for key, value in data.dict(exclude_unset=True).items():
        setattr(scholarship, key, value)
    db.commit()
    db.refresh(scholarship)
    return scholarship


# Delete
def delete_scholarship(db: Session, scholarship_id: int):
    scholarship = get_scholarship(db, scholarship_id)
    if not scholarship:
        return None
    db.delete(scholarship)
    db.commit()
    return scholarship

################## Parent  #######################


def create_parent(db: Session, parent: schemas.ParentCreate):
    student = db.query(models.Student).filter(models.Student.admission_no == parent.admission_no).first()
    if not student:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student with given admission_no not found")

    db_parent = models.Parent(**parent.dict())
    db.add(db_parent)
    db.commit()
    db.refresh(db_parent)
    return db_parent


def get_all_parents(db: Session):
    return db.query(models.Parent).all()


def get_parent_by_id(db: Session, parent_id: int):
    parent = db.query(models.Parent).filter(models.Parent.id == parent_id).first()
    if not parent:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Parent not found")
    return parent


def update_parent(db: Session, parent_id: int, update_data: schemas.ParentUpdate):
    db_parent = db.query(models.Parent).filter(models.Parent.id == parent_id).first()
    if not db_parent:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Parent not found")
    
    for key, value in update_data.dict(exclude_unset=True).items():
        setattr(db_parent, key, value)

    db.commit()
    db.refresh(db_parent)
    return db_parent


def delete_parent(db: Session, parent_id: int):
    db_parent = db.query(models.Parent).filter(models.Parent.id == parent_id).first()
    if not db_parent:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Parent not found")
    
    db.delete(db_parent)
    db.commit()
    return {"detail": "Parent deleted successfully"}