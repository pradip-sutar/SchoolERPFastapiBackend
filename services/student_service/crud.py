from sqlalchemy.orm import Session
from . import models, schemas
from sqlalchemy.orm import joinedload
from fastapi import HTTPException, status
from services.master_service.models import ClubDetails



def create_student(db: Session, student: schemas.StudentCreate):
    db_student = models.Student(**student.dict())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


def get_student(db: Session, admission_no: int):
    student = db.query(models.Student).filter(models.Student.admission_no == admission_no).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


def get_all_students(db: Session):
    return db.query(models.Student).all()


def delete_student(db: Session, admission_no: int):
    student = db.query(models.Student).filter(models.Student.admission_no == admission_no).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    db.delete(student)
    db.commit()
    return {"msg": "Deleted successfully"}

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

##################### Club Membership  #######################


def create_membership(db: Session, membership: schemas.ClubMembershipCreate):
    # Check student exists
    student = db.query(models.Student).filter_by(admission_no=membership.admission_no).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    # Check club exists
    club = db.query(ClubDetails).filter_by(id=membership.club_name).first()
    if not club:
        raise HTTPException(status_code=404, detail="Club not found")

    # Create new membership
    db_membership = models.ClubMembership(**membership.dict())
    db.add(db_membership)
    db.commit()
    db.refresh(db_membership)
    return db_membership


def get_membership(db: Session, membership_id: int):
    membership = db.query(models.ClubMembership).filter_by(id=membership_id).first()
    if not membership:
        raise HTTPException(status_code=404, detail="Membership not found")
    return membership


def get_all_memberships(db: Session):
    return db.query(models.ClubMembership).all()


def update_membership(db: Session, membership_id: int, updates: schemas.ClubMembershipUpdate):
    membership = db.query(models.ClubMembership).filter_by(id=membership_id).first()
    if not membership:
        raise HTTPException(status_code=404, detail="Membership not found")

    for key, value in updates.dict(exclude_unset=True).items():
        setattr(membership, key, value)

    db.commit()
    db.refresh(membership)
    return membership


def delete_membership(db: Session, membership_id: int):
    membership = db.query(models.ClubMembership).filter_by(id=membership_id).first()
    if not membership:
        raise HTTPException(status_code=404, detail="Membership not found")
    db.delete(membership)
    db.commit()
    return {"detail": "Membership deleted successfully"}