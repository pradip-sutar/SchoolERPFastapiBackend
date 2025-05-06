from fastapi import HTTPException
from sqlalchemy.orm import Session
from .repository import *
from . import schemas

########################### Student  #######################

class StudentService:
    def __init__(self, db: Session):
        self.repo = StudentRepository(db)

    def create_student(self, student: schemas.StudentCreate):
        return self.repo.create(student)

    def get_student(self, admission_no: int):
        return self.repo.get_by_id(admission_no)

    def get_all_students(self, skip: int = 0, limit: int = 100):
        return self.repo.get_all(skip, limit)

    def update_student(self, admission_no: int, student: schemas.StudentCreate):
        return self.repo.update(admission_no, student)

    def delete_student(self, admission_no: int):
        return self.repo.delete(admission_no)

############### scholarship ###############

class ScholarshipService:
    def __init__(self, db: Session):
        self.repo = ScholarshipRepository(db)

    def get_all(self):
        return self.repo.get_all()

    def get_one(self, id: int):
        result = self.repo.get_by_id(id)
        if not result:
            raise HTTPException(status_code=404, detail="Scholarship not found")
        return result

    def create(self, data: schemas.ScholarshipCreate):
        return self.repo.create(data)

    def update(self, id: int, data: schemas.ScholarshipUpdate):
        updated = self.repo.update(id, data)
        if not updated:
            raise HTTPException(status_code=404, detail="Scholarship not found")
        return updated

    def delete(self, id: int):
        deleted = self.repo.delete(id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Scholarship not found")
        return deleted

##################################### Parent  #######################

class ParentService:
    def __init__(self, db: Session):
        self.repo = ParentRepository(db)

    def get_all(self):
        return self.repo.get_all()

    def get_one(self, id: int):
        result = self.repo.get_by_id(id)
        if not result:
            raise HTTPException(status_code=404, detail="Parent not found")
        return result

    def create(self, data: schemas.ParentCreate):
        return self.repo.create(data)

    def update(self, id: int, data: schemas.ParentUpdate):
        updated = self.repo.update(id, data)
        if not updated:
            raise HTTPException(status_code=404, detail="Parent not found")
        return updated

    def delete(self, id: int):
        deleted = self.repo.delete(id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Parent not found")
        return deleted
    
####################################### ClubMembership  #######################

class ClubMembershipService:
    def __init__(self, db: Session):
        self.repo = ClubMembershipRepository(db)

    def get_all(self):
        return self.repo.get_all()

    def get_one(self, id: int):
        result = self.repo.get_by_id(id)
        if not result:
            raise HTTPException(status_code=404, detail="Club membership not found")
        return result

    def create(self, data: schemas.ClubMembershipCreate):
        return self.repo.create(data)

    def update(self, id: int, data: schemas.ClubMembershipUpdate):
        updated = self.repo.update(id, data)
        if not updated:
            raise HTTPException(status_code=404, detail="Club membership not found")
        return updated

    def delete(self, id: int):
        deleted = self.repo.delete(id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Club membership not found")
        return deleted