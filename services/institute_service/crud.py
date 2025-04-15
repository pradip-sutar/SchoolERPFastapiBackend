from sqlalchemy.orm import Session
from . import models, schemas

def create_institute_staff(db: Session, staff: schemas.InstituteStaffCreate):
    db_staff = models.InstituteStaff(**staff.dict())
    db.add(db_staff)
    db.commit()
    db.refresh(db_staff)
    return db_staff

def get_all_staff(db: Session):
    return db.query(models.InstituteStaff).all()

##################### ############### institute_profile ###############################


def create_institute(db: Session, data: schemas.InstituteProfileCreate):
    inst = models.InstituteProfile(**data.dict())
    db.add(inst)
    db.commit()
    db.refresh(inst)
    return inst

def get_institute(db: Session, institute_id: int):
    return db.query(models.InstituteProfile).filter(models.InstituteProfile.id == institute_id).first()

def get_all_institutes(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.InstituteProfile).offset(skip).limit(limit).all()

def update_institute(db: Session, institute_id: int, data: schemas.InstituteProfileUpdate):
    inst = db.query(models.InstituteProfile).filter(models.InstituteProfile.id == institute_id).first()
    if inst:
        for key, value in data.dict(exclude_unset=True).items():
            setattr(inst, key, value)
        db.commit()
        db.refresh(inst)
    return inst

def delete_institute(db: Session, institute_id: int):
    inst = db.query(models.InstituteProfile).filter(models.InstituteProfile.id == institute_id).first()
    if inst:
        db.delete(inst)
        db.commit()
    return inst

################################# COMMITTEE ###############################


def create_committee(db: Session, committee: schemas.CommitteeCreate):
    db_committee = models.Committee(**committee.dict())
    db.add(db_committee)
    db.commit()
    db.refresh(db_committee)
    return db_committee

def get_committees(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Committee).offset(skip).limit(limit).all()

def get_committee(db: Session, committee_id: int):
    return db.query(models.Committee).filter(models.Committee.id == committee_id).first()

def update_committee(db: Session, committee_id: int, committee: schemas.CommitteeUpdate):
    db_committee = get_committee(db, committee_id)
    if not db_committee:
        return None
    for field, value in committee.dict().items():
        setattr(db_committee, field, value)
    db.commit()
    db.refresh(db_committee)
    return db_committee

def delete_committee(db: Session, committee_id: int):
    db_committee = get_committee(db, committee_id)
    if not db_committee:
        return None
    db.delete(db_committee)
    db.commit()
    return db_committee

############################### committee_members ###############################


# --- Committee Member CRUD ---
def create_committee_member(db: Session, member: schemas.CommitteeMemberCreate):
    db_member = models.CommitteeMember(**member.dict())
    db.add(db_member)
    db.commit()
    db.refresh(db_member)
    return db_member

def get_committee_members(db: Session):
    return db.query(models.CommitteeMember).all()

def get_committee_member(db: Session, member_id: int):
    return db.query(models.CommitteeMember).filter(models.CommitteeMember.id == member_id).first()

def update_committee_member(db: Session, member_id: int, updated: schemas.CommitteeMemberCreate):
    db_member = get_committee_member(db, member_id)
    if db_member:
        for key, value in updated.dict().items():
            setattr(db_member, key, value)
        db.commit()
        db.refresh(db_member)
    return db_member

def delete_committee_member(db: Session, member_id: int):
    db_member = get_committee_member(db, member_id)
    if db_member:
        db.delete(db_member)
        db.commit()
    return db_member

################################# principal ###############################


def create_principal(db: Session, principal: schemas.PrincipalCreate):
    db_principal = models.Principal(**principal.dict())
    db.add(db_principal)
    db.commit()
    db.refresh(db_principal)
    return db_principal

def get_principal(db: Session, principal_id: int):
    return db.query(models.Principal).filter(models.Principal.id == principal_id).first()

def get_all_principals(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.Principal).offset(skip).limit(limit).all()

def update_principal(db: Session, principal_id: int, updates: schemas.PrincipalUpdate):
    db_principal = get_principal(db, principal_id)
    if not db_principal:
        return None
    for key, value in updates.dict(exclude_unset=True).items():
        setattr(db_principal, key, value)
    db.commit()
    db.refresh(db_principal)
    return db_principal

def delete_principal(db: Session, principal_id: int):
    db_principal = get_principal(db, principal_id)
    if not db_principal:
        return None
    db.delete(db_principal)
    db.commit()
    return db_principal

############################# subject ###############################

# CREATE
def create_subject(db: Session, subject: schemas.SubjectCreate):
    db_subject = models.Subject(**subject.dict())
    db.add(db_subject)
    db.commit()
    db.refresh(db_subject)
    return db_subject

# READ ONE
def get_subject(db: Session, subject_id: int):
    return db.query(models.Subject).filter(models.Subject.id == subject_id).first()

# READ ALL
def get_all_subjects(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.Subject).offset(skip).limit(limit).all()

# UPDATE
def update_subject(db: Session, subject_id: int, updates: schemas.SubjectUpdate):
    db_subject = get_subject(db, subject_id)
    if not db_subject:
        return None
    for key, value in updates.dict(exclude_unset=True).items():
        setattr(db_subject, key, value)
    db.commit()
    db.refresh(db_subject)
    return db_subject

# DELETE
def delete_subject(db: Session, subject_id: int):
    db_subject = get_subject(db, subject_id)
    if not db_subject:
        return None
    db.delete(db_subject)
    db.commit()
    return db_subject