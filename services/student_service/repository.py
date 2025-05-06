from sqlalchemy.orm import Session
from . import models, schemas
from typing import Optional

########################## Student  #######################

class StudentRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, student: schemas.StudentCreate) -> models.Student:
        db_student = models.Student(**student.dict())
        self.db.add(db_student)
        self.db.commit()
        self.db.refresh(db_student)
        return db_student

    def get_by_id(self, admission_no: int) -> Optional[models.Student]:
        return self.db.query(models.Student).filter(models.Student.admission_no == admission_no).first()

    def get_all(self, skip: int = 0, limit: int = 100) -> list[models.Student]:
        return self.db.query(models.Student).offset(skip).limit(limit).all()

    def update(self, admission_no: int, student: schemas.StudentCreate) -> Optional[models.Student]:
        db_student = self.get_by_id(admission_no)
        if db_student:
            for field, value in student.dict(exclude_unset=True).items():
                setattr(db_student, field, value)
            self.db.commit()
            self.db.refresh(db_student)
        return db_student

    def delete(self, admission_no: int) -> Optional[models.Student]:
        db_student = self.get_by_id(admission_no)
        if db_student:
            self.db.delete(db_student)
            self.db.commit()
        return db_student

######################## Scholarship  #######################

class ScholarshipRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.Scholarship).all()

    def get_by_id(self, scholarship_id: int):
        return self.db.query(models.Scholarship).filter(models.Scholarship.id == scholarship_id).first()

    def create(self, scholarship_data: schemas.ScholarshipCreate):
        scholarship = models.Scholarship(**scholarship_data.dict())
        self.db.add(scholarship)
        self.db.commit()
        self.db.refresh(scholarship)
        return scholarship

    def update(self, scholarship_id: int, scholarship_data: schemas.ScholarshipUpdate):
        scholarship = self.get_by_id(scholarship_id)
        if not scholarship:
            return None
        for field, value in scholarship_data.dict().items():
            setattr(scholarship, field, value)
        self.db.commit()
        self.db.refresh(scholarship)
        return scholarship

    def delete(self, scholarship_id: int):
        scholarship = self.get_by_id(scholarship_id)
        if not scholarship:
            return None
        self.db.delete(scholarship)
        self.db.commit()
        return scholarship
    
########################## Parent  #######################

class ParentRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.Parent).all()

    def get_by_id(self, parent_id: int):
        return self.db.query(models.Parent).filter(models.Parent.id == parent_id).first()

    def create(self, parent_data: schemas.ParentCreate):
        parent = models.Parent(**parent_data.dict())
        self.db.add(parent)
        self.db.commit()
        self.db.refresh(parent)
        return parent

    def update(self, parent_id: int, parent_data: schemas.ParentUpdate):
        parent = self.get_by_id(parent_id)
        if not parent:
            return None
        for field, value in parent_data.dict(exclude_unset=True).items():
            setattr(parent, field, value)
        self.db.commit()
        self.db.refresh(parent)
        return parent

    def delete(self, parent_id: int):
        parent = self.get_by_id(parent_id)
        if not parent:
            return None
        self.db.delete(parent)
        self.db.commit()
        return parent
    
############################# ClubMembership  #######################

class ClubMembershipRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.ClubMembership).all()

    def get_by_id(self, membership_id: int):
        return self.db.query(models.ClubMembership).filter(models.ClubMembership.id == membership_id).first()

    def create(self, membership_data: schemas.ClubMembershipCreate):
        new_membership = models.ClubMembership(**membership_data.dict())
        self.db.add(new_membership)
        self.db.commit()
        self.db.refresh(new_membership)
        return new_membership

    def update(self, membership_id: int, membership_data: schemas.ClubMembershipUpdate):
        membership = self.get_by_id(membership_id)
        if not membership:
            return None
        for field, value in membership_data.dict(exclude_unset=True).items():
            setattr(membership, field, value)
        self.db.commit()
        self.db.refresh(membership)
        return membership

    def delete(self, membership_id: int):
        membership = self.get_by_id(membership_id)
        if not membership:
            return None
        self.db.delete(membership)
        self.db.commit()
        return membership