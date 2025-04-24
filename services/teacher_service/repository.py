# teacher_service/repository.py
from sqlalchemy.orm import Session
from . import models, schemas

def create_teacher(db: Session, teacher: schemas.TeacherCreate):
    new_teacher = models.Teacher(**teacher.dict())
    db.add(new_teacher)
    db.commit()
    db.refresh(new_teacher)
    return new_teacher

def get_teacher(db: Session, teacher_id: int):
    return db.query(models.Teacher).filter(models.Teacher.id == teacher_id).first()

def get_teachers(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.Teacher).offset(skip).limit(limit).all()

def update_teacher(db: Session, teacher_id: int, teacher_data: schemas.TeacherUpdate):
    teacher = db.query(models.Teacher).filter(models.Teacher.id == teacher_id).first()
    if not teacher:
        return None
    for key, value in teacher_data.dict(exclude_unset=True).items():
        setattr(teacher, key, value)
    db.commit()
    db.refresh(teacher)
    return teacher

def delete_teacher(db: Session, teacher_id: int):
    teacher = get_teacher(db, teacher_id)
    if teacher:
        db.delete(teacher)
        db.commit()
    return teacher
def create_staff(db: Session, staff: schemas.NonTeachingStaffCreate):
    db_staff = models.NonTeachingStaff(**staff.dict())
    db.add(db_staff)
    db.commit()
    db.refresh(db_staff)
    return db_staff


def get_staff(db: Session, staff_id: int):
    return db.query(models.NonTeachingStaff).filter(models.NonTeachingStaff.id == staff_id).first()


def get_all_staff(db: Session):
    return db.query(models.NonTeachingStaff).all()


def update_staff(db: Session, staff_id: int, staff: schemas.NonTeachingStaffUpdate):
    db_staff = db.query(models.NonTeachingStaff).filter(models.NonTeachingStaff.id == staff_id).first()
    if db_staff:
        for key, value in staff.dict().items():
            setattr(db_staff, key, value)
        db.commit()
        db.refresh(db_staff)
    return db_staff


def delete_staff(db: Session, staff_id: int):
    db_staff = db.query(models.NonTeachingStaff).filter(models.NonTeachingStaff.id == staff_id).first()
    if db_staff:
        db.delete(db_staff)
        db.commit()
    return db_staff