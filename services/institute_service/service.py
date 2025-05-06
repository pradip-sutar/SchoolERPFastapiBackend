from fastapi import HTTPException
from sqlalchemy.orm import Session
from . import schemas
from .repository import *

################################## institute_staff ###############################

class InstituteStaffService:
    def __init__(self, db: Session):
        self.repo = InstituteStaffRepository(db)

    def get_all_staff(self):
        return self.repo.get_all()

    def get_staff(self, staff_id: int):
        staff = self.repo.get_by_id(staff_id)
        if not staff:
            raise HTTPException(status_code=404, detail="Staff not found")
        return staff

    def create_staff(self, data: schemas.InstituteStaffCreate):
        return self.repo.create(data)

    def update_staff(self, staff_id: int, data: schemas.InstituteStaffCreate):
        updated = self.repo.update(staff_id, data)
        if not updated:
            raise HTTPException(status_code=404, detail="Staff not found")
        return updated

    def delete_staff(self, staff_id: int):
        deleted = self.repo.delete(staff_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Staff not found")
        return deleted

################################## institute_profile ###############################

class InstituteProfileService:
    def __init__(self, db: Session):
        self.repo = InstituteProfileRepository(db)

    def get_all_profiles(self):
        return self.repo.get_all()

    def get_profile(self, profile_id: int):
        profile = self.repo.get_by_id(profile_id)
        if not profile:
            raise HTTPException(status_code=404, detail="Institute profile not found")
        return profile

    def create_profile(self, data: schemas.InstituteProfileCreate):
        return self.repo.create(data)

    def update_profile(self, profile_id: int, data: schemas.InstituteProfileUpdate):
        updated = self.repo.update(profile_id, data)
        if not updated:
            raise HTTPException(status_code=404, detail="Institute profile not found")
        return updated

    def delete_profile(self, profile_id: int):
        deleted = self.repo.delete(profile_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Institute profile not found")
        return deleted
    
################################### committee ###############################

class CommitteeService:
    def __init__(self, db: Session):
        self.repo = CommitteeRepository(db)

    def get_all_committees(self):
        return self.repo.get_all()

    def get_committee(self, committee_id: int):
        committee = self.repo.get_by_id(committee_id)
        if not committee:
            raise HTTPException(status_code=404, detail="Committee not found")
        return committee

    def create_committee(self, data: schemas.CommitteeCreate):
        return self.repo.create(data)

    def update_committee(self, committee_id: int, data: schemas.CommitteeUpdate):
        updated = self.repo.update(committee_id, data)
        if not updated:
            raise HTTPException(status_code=404, detail="Committee not found")
        return updated

    def delete_committee(self, committee_id: int):
        deleted = self.repo.delete(committee_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Committee not found")
        return deleted
    
################################# committee_members ###############################

class CommitteeMemberService:
    def __init__(self, db: Session):
        self.repo = CommitteeMemberRepository(db)

    def get_all_members(self):
        return self.repo.get_all()

    def get_member(self, member_id: int):
        member = self.repo.get_by_id(member_id)
        if not member:
            raise HTTPException(status_code=404, detail="Committee member not found")
        return member

    def create_member(self, data: schemas.CommitteeMemberCreate):
        return self.repo.create(data)

    def update_member(self, member_id: int, data: schemas.CommitteeMemberCreate):
        updated = self.repo.update(member_id, data)
        if not updated:
            raise HTTPException(status_code=404, detail="Committee member not found")
        return updated

    def delete_member(self, member_id: int):
        deleted = self.repo.delete(member_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Committee member not found")
        return deleted
    
############################## principal ###############################

class PrincipalService:
    def __init__(self, db: Session):
        self.repo = PrincipalRepository(db)

    def get_all(self):
        return self.repo.get_all()

    def get_one(self, principal_id: int):
        principal = self.repo.get_by_id(principal_id)
        if not principal:
            raise HTTPException(status_code=404, detail="Principal not found")
        return principal

    def create(self, data: schemas.PrincipalCreate):
        return self.repo.create(data)

    def update(self, principal_id: int, data: schemas.PrincipalUpdate):
        updated = self.repo.update(principal_id, data)
        if not updated:
            raise HTTPException(status_code=404, detail="Principal not found")
        return updated

    def delete(self, principal_id: int):
        deleted = self.repo.delete(principal_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Principal not found")
        return deleted
    
############################# subjects ###############################

class SubjectService:
    def __init__(self, db: Session):
        self.repo = SubjectRepository(db)

    def get_all(self):
        return self.repo.get_all()

    def get_one(self, subject_id: int):
        subject = self.repo.get_by_id(subject_id)
        if not subject:
            raise HTTPException(status_code=404, detail="Subject not found")
        return subject

    def create(self, subject_data: schemas.SubjectCreate):
        return self.repo.create(subject_data)

    def update(self, subject_id: int, subject_data: schemas.SubjectUpdate):
        subject = self.repo.update(subject_id, subject_data)
        if not subject:
            raise HTTPException(status_code=404, detail="Subject not found")
        return subject

    def delete(self, subject_id: int):
        subject = self.repo.delete(subject_id)
        if not subject:
            raise HTTPException(status_code=404, detail="Subject not found")
        return subject