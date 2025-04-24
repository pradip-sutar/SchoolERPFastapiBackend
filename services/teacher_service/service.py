# teacher_service/service.py
from sqlalchemy.orm import Session
from . import repository
from typing import Optional
from datetime import date
from .models import *
from .schemas import *
from .repository import *

def create_teacher_service(db: Session, teacher: schemas.TeacherCreate):
    return repository.create_teacher(db, teacher)

def read_teacher_service(db: Session, teacher_id: int):
    return repository.get_teacher(db, teacher_id)

def read_all_teachers_service(db: Session, skip: int = 0, limit: int = 10):
    return repository.get_teachers(db, skip, limit)

def update_teacher_service(db: Session, teacher_id: int, teacher_data: schemas.TeacherUpdate):
    return repository.update_teacher(db, teacher_id, teacher_data)

def delete_teacher_service(db: Session, teacher_id: int):
    return repository.delete_teacher(db, teacher_id)



def create_staff_service(db: Session, staff: schemas.NonTeachingStaffCreate):
    return repository.create_staff(db, staff)


def get_staff_service(db: Session, staff_id: int):
    return repository.get_staff(db, staff_id)


def get_all_staff_service(db: Session):
    return repository.get_all_staff(db)


def update_staff_service(db: Session, staff_id: int, staff: schemas.NonTeachingStaffUpdate):
    return repository.update_staff(db, staff_id, staff)


def delete_staff_service(db: Session, staff_id: int):
    return repository.delete_staff(db, staff_id)
