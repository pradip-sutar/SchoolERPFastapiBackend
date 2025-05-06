from sqlalchemy.orm import Session
from . import models, schemas
from datetime import datetime

################################# institute_staff ###############################

class InstituteStaffRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.InstituteStaff).all()

    def get_by_id(self, staff_id: int):
        return self.db.query(models.InstituteStaff).filter(models.InstituteStaff.id == staff_id).first()

    def create(self, staff_data: schemas.InstituteStaffCreate):
        db_staff = models.InstituteStaff(**staff_data.dict())
        self.db.add(db_staff)
        self.db.commit()
        self.db.refresh(db_staff)
        return db_staff

    def update(self, staff_id: int, staff_data: schemas.InstituteStaffCreate):
        db_staff = self.get_by_id(staff_id)
        if not db_staff:
            return None
        for key, value in staff_data.dict(exclude_unset=True).items():
            setattr(db_staff, key, value)
        self.db.commit()
        self.db.refresh(db_staff)
        return db_staff

    def delete(self, staff_id: int):
        db_staff = self.get_by_id(staff_id)
        if not db_staff:
            return None
        self.db.delete(db_staff)
        self.db.commit()
        return db_staff

################################# institute_profile ###############################

class InstituteProfileRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.InstituteProfile).all()

    def get_by_id(self, profile_id: int):
        return self.db.query(models.InstituteProfile).filter(models.InstituteProfile.id == profile_id).first()

    def create(self, profile_data: schemas.InstituteProfileCreate):
        db_profile = models.InstituteProfile(**profile_data.dict())
        self.db.add(db_profile)
        self.db.commit()
        self.db.refresh(db_profile)
        return db_profile

    def update(self, profile_id: int, profile_data: schemas.InstituteProfileUpdate):
        db_profile = self.get_by_id(profile_id)
        if not db_profile:
            return None
        for key, value in profile_data.dict(exclude_unset=True).items():
            setattr(db_profile, key, value)
        self.db.commit()
        self.db.refresh(db_profile)
        return db_profile

    def delete(self, profile_id: int):
        db_profile = self.get_by_id(profile_id)
        if not db_profile:
            return None
        self.db.delete(db_profile)
        self.db.commit()
        return db_profile
    
################################# committee ###############################

class CommitteeRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.Committee).all()

    def get_by_id(self, committee_id: int):
        return self.db.query(models.Committee).filter(models.Committee.id == committee_id).first()

    def create(self, committee_data: schemas.CommitteeCreate):
        db_committee = models.Committee(
            **committee_data.dict(),
            created_at=datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S"),
            created_by="System"  # Replace with actual user if available
        )
        self.db.add(db_committee)
        self.db.commit()
        self.db.refresh(db_committee)
        return db_committee

    def update(self, committee_id: int, committee_data: schemas.CommitteeUpdate):
        db_committee = self.get_by_id(committee_id)
        if not db_committee:
            return None
        for key, value in committee_data.dict(exclude_unset=True).items():
            setattr(db_committee, key, value)
        self.db.commit()
        self.db.refresh(db_committee)
        return db_committee

    def delete(self, committee_id: int):
        db_committee = self.get_by_id(committee_id)
        if not db_committee:
            return None
        self.db.delete(db_committee)
        self.db.commit()
        return db_committee
    
################################## committee_members ###############################

class CommitteeMemberRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.CommitteeMember).all()

    def get_by_id(self, member_id: int):
        return self.db.query(models.CommitteeMember).filter(models.CommitteeMember.id == member_id).first()

    def create(self, member_data: schemas.CommitteeMemberCreate):
        db_member = models.CommitteeMember(**member_data.dict())
        self.db.add(db_member)
        self.db.commit()
        self.db.refresh(db_member)
        return db_member

    def update(self, member_id: int, member_data: schemas.CommitteeMemberCreate):
        db_member = self.get_by_id(member_id)
        if not db_member:
            return None
        for key, value in member_data.dict().items():
            setattr(db_member, key, value)
        self.db.commit()
        self.db.refresh(db_member)
        return db_member

    def delete(self, member_id: int):
        db_member = self.get_by_id(member_id)
        if not db_member:
            return None
        self.db.delete(db_member)
        self.db.commit()
        return db_member
    
################################## principal ###############################

class PrincipalRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.Principal).all()

    def get_by_id(self, principal_id: int):
        return self.db.query(models.Principal).filter(models.Principal.id == principal_id).first()

    def create(self, data: schemas.PrincipalCreate):
        db_principal = models.Principal(**data.dict())
        self.db.add(db_principal)
        self.db.commit()
        self.db.refresh(db_principal)
        return db_principal

    def update(self, principal_id: int, data: schemas.PrincipalUpdate):
        db_principal = self.get_by_id(principal_id)
        if not db_principal:
            return None
        for key, value in data.dict().items():
            setattr(db_principal, key, value)
        self.db.commit()
        self.db.refresh(db_principal)
        return db_principal

    def delete(self, principal_id: int):
        db_principal = self.get_by_id(principal_id)
        if not db_principal:
            return None
        self.db.delete(db_principal)
        self.db.commit()
        return db_principal
    
############################## subject ###############################

class SubjectRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.Subject).all()

    def get_by_id(self, subject_id: int):
        return self.db.query(models.Subject).filter(models.Subject.id == subject_id).first()

    def create(self, subject_data: schemas.SubjectCreate):
        subject = models.Subject(**subject_data.dict())
        self.db.add(subject)
        self.db.commit()
        self.db.refresh(subject)
        return subject

    def update(self, subject_id: int, update_data: schemas.SubjectUpdate):
        subject = self.get_by_id(subject_id)
        if not subject:
            return None
        for field, value in update_data.dict().items():
            setattr(subject, field, value)
        self.db.commit()
        self.db.refresh(subject)
        return subject

    def delete(self, subject_id: int):
        subject = self.get_by_id(subject_id)
        if not subject:
            return None
        self.db.delete(subject)
        self.db.commit()
        return subject