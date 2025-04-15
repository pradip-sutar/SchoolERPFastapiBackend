from fastapi import APIRouter, Depends ,HTTPException
from sqlalchemy.orm import Session
from db.database import get_db
from . import crud, schemas

router = APIRouter(tags=["Institute"])

@router.post("/staff/", response_model=schemas.InstituteStaffOut)
def create_staff(staff: schemas.InstituteStaffCreate, db: Session = Depends(get_db)):
    return crud.create_institute_staff(db, staff)

@router.get("/staff/", response_model=list[schemas.InstituteStaffOut])
def get_staff(db: Session = Depends(get_db)):
    return crud.get_all_staff(db)

################################ institute_profile ###############################


@router.post("/institute_profile/", response_model=schemas.InstituteProfileOut)
def create_institute_profile(data: schemas.InstituteProfileCreate, db: Session = Depends(get_db)):
    return crud.create_institute(db, data)

@router.get("/institute_profile/{institute_id}", response_model=schemas.InstituteProfileOut)
def read_institute_profile(institute_id: int, db: Session = Depends(get_db)):
    inst = crud.get_institute(db, institute_id)
    if not inst:
        raise HTTPException(status_code=404, detail="Institute not found")
    return inst

@router.get("/institute_profile/", response_model=list[schemas.InstituteProfileOut])
def read_all_institutes(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return crud.get_all_institutes(db, skip, limit)

@router.put("/institute_profile/{institute_id}", response_model=schemas.InstituteProfileOut)
def update_institute_profile(institute_id: int, data: schemas.InstituteProfileUpdate, db: Session = Depends(get_db)):
    inst = crud.update_institute(db, institute_id, data)
    if not inst:
        raise HTTPException(status_code=404, detail="Institute not found")
    return inst

@router.delete("/institute_profile/{institute_id}")
def delete_institute_profile(institute_id: int, db: Session = Depends(get_db)):
    inst = crud.delete_institute(db, institute_id)
    if not inst:
        raise HTTPException(status_code=404, detail="Institute not found")
    return {"detail": "Institute deleted"}

################################## committee ###############################

@router.post("/committee/", response_model=schemas.CommitteeOut)
def create_committee(committee: schemas.CommitteeCreate, db: Session = Depends(get_db)):
    return crud.create_committee(db, committee)

@router.get("/committee/", response_model=list[schemas.CommitteeOut])
def read_committees(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_committees(db, skip=skip, limit=limit)

@router.get("/committee/{committee_id}", response_model=schemas.CommitteeOut)
def read_committee(committee_id: int, db: Session = Depends(get_db)):
    db_committee = crud.get_committee(db, committee_id)
    if not db_committee:
        raise HTTPException(status_code=404, detail="Committee not found")
    return db_committee

@router.put("/committee/{committee_id}", response_model=schemas.CommitteeOut)
def update_committee(committee_id: int, committee: schemas.CommitteeUpdate, db: Session = Depends(get_db)):
    updated = crud.update_committee(db, committee_id, committee)
    if not updated:
        raise HTTPException(status_code=404, detail="Committee not found")
    return updated

@router.delete("/committee/{committee_id}")
def delete_committee(committee_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_committee(db, committee_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Committee not found")
    return {"detail": "Committee deleted"}

######################################### committee_members ###############################


@router.post("/committee_member/", response_model=schemas.CommitteeMember)
def create_member(member: schemas.CommitteeMemberCreate, db: Session = Depends(get_db)):
    return crud.create_committee_member(db, member)

@router.get("/committee_member/", response_model=list[schemas.CommitteeMember])
def list_members(db: Session = Depends(get_db)):
    return crud.get_committee_members(db)

@router.get("/committee_member/{member_id}", response_model=schemas.CommitteeMember)
def get_member(member_id: int, db: Session = Depends(get_db)):
    member = crud.get_committee_member(db, member_id)
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")
    return member

@router.put("/committee_member/{member_id}", response_model=schemas.CommitteeMember)
def update_member(member_id: int, member: schemas.CommitteeMemberCreate, db: Session = Depends(get_db)):
    updated = crud.update_committee_member(db, member_id, member)
    if not updated:
        raise HTTPException(status_code=404, detail="Member not found")
    return updated

@router.delete("/committee_member/{member_id}")
def delete_member(member_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_committee_member(db, member_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Member not found")
    return {"detail": "Member deleted"}

######################################### principal ###############################


@router.post("/principal/", response_model=schemas.PrincipalOut)
def create_principal(principal: schemas.PrincipalCreate, db: Session = Depends(get_db)):
    return crud.create_principal(db, principal)

@router.get("/principal/{principal_id}", response_model=schemas.PrincipalOut)
def read_principal(principal_id: int, db: Session = Depends(get_db)):
    db_principal = crud.get_principal(db, principal_id)
    if db_principal is None:
        raise HTTPException(status_code=404, detail="Principal not found")
    return db_principal

@router.get("/principal/", response_model=list[schemas.PrincipalOut])
def read_all_principals(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return crud.get_all_principals(db, skip, limit)

@router.put("/principal/{principal_id}", response_model=schemas.PrincipalOut)
def update_principal(principal_id: int, updates: schemas.PrincipalUpdate, db: Session = Depends(get_db)):
    updated = crud.update_principal(db, principal_id, updates)
    if updated is None:
        raise HTTPException(status_code=404, detail="Principal not found")
    return updated

@router.delete("/principal/{principal_id}", response_model=schemas.PrincipalOut)
def delete_principal(principal_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_principal(db, principal_id)
    if deleted is None:
        raise HTTPException(status_code=404, detail="Principal not found")
    return deleted

############################## subjects ###############################


@router.post("/subject/", response_model=schemas.SubjectOut)
def create_subject(subject: schemas.SubjectCreate, db: Session = Depends(get_db)):
    return crud.create_subject(db, subject)

@router.get("/subject/{subject_id}", response_model=schemas.SubjectOut)
def read_subject(subject_id: int, db: Session = Depends(get_db)):
    subject = crud.get_subject(db, subject_id)
    if not subject:
        raise HTTPException(status_code=404, detail="Subject not found")
    return subject

@router.get("/subject/", response_model=list[schemas.SubjectOut])
def read_all_subjects(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return crud.get_all_subjects(db, skip, limit)

@router.put("/subject/{subject_id}", response_model=schemas.SubjectOut)
def update_subject(subject_id: int, subject_data: schemas.SubjectUpdate, db: Session = Depends(get_db)):
    updated = crud.update_subject(db, subject_id, subject_data)
    if not updated:
        raise HTTPException(status_code=404, detail="Subject not found")
    return updated

@router.delete("/subject/{subject_id}", response_model=schemas.SubjectOut)
def delete_subject(subject_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_subject(db, subject_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Subject not found")
    return deleted