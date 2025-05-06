from fastapi import APIRouter, Depends ,HTTPException,status
from sqlalchemy.orm import Session
from db.database import get_db
from . import schemas,service,crud
router = APIRouter(tags=["Institute"])

################################# institute_staff ###############################

def get_service(db: Session = Depends(get_db)) -> service.InstituteStaffService:
    return service.InstituteStaffService(db)

@router.get("/staff/", response_model=list[schemas.InstituteStaffOut])
def read_all(service: service.InstituteStaffService = Depends(get_service)):
    return service.get_all_staff()

@router.get("/staff/{staff_id}", response_model=schemas.InstituteStaffOut)
def read_one(staff_id: int, service: service.InstituteStaffService = Depends(get_service)):
    return service.get_staff(staff_id)

@router.post("/staff/", response_model=schemas.InstituteStaffOut, status_code=status.HTTP_201_CREATED)
def create(data: schemas.InstituteStaffCreate, service: service.InstituteStaffService = Depends(get_service)):
    return service.create_staff(data)

@router.put("/staff/{staff_id}", response_model=schemas.InstituteStaffOut)
def update(staff_id: int, data: schemas.InstituteStaffCreate, service: service.InstituteStaffService = Depends(get_service)):
    return service.update_staff(staff_id, data)

@router.delete("/staff/{staff_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(staff_id: int, service: service.InstituteStaffService = Depends(get_service)):
    service.delete_staff(staff_id)

################################ institute_profile ###############################

def get_service(db: Session = Depends(get_db)) -> service.InstituteProfileService:
    return service.InstituteProfileService(db)

@router.get("/institute_profile/", response_model=list[schemas.InstituteProfileOut])
def get_profiles(service: service.InstituteProfileService = Depends(get_service)):
    return service.get_all_profiles()

@router.get("/institute_profile/{profile_id}", response_model=schemas.InstituteProfileOut)
def get_profile(profile_id: int, service: service.InstituteProfileService = Depends(get_service)):
    return service.get_profile(profile_id)

@router.post("/institute_profile/", response_model=schemas.InstituteProfileOut, status_code=status.HTTP_201_CREATED)
def create_profile(data: schemas.InstituteProfileCreate, service: service.InstituteProfileService = Depends(get_service)):
    return service.create_profile(data)

@router.put("/institute_profile/{profile_id}", response_model=schemas.InstituteProfileOut)
def update_profile(profile_id: int, data: schemas.InstituteProfileUpdate, service: service.InstituteProfileService = Depends(get_service)):
    return service.update_profile(profile_id, data)

@router.delete("/institute_profile/{profile_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_profile(profile_id: int, service: service.InstituteProfileService = Depends(get_service)):
    service.delete_profile(profile_id)

################################## committee ###############################

def get_service(db: Session = Depends(get_db)) -> service.CommitteeService:
    return service.CommitteeService(db)

@router.get("/committee/", response_model=list[schemas.CommitteeOut])
def list_committees(service: service.CommitteeService = Depends(get_service)):
    return service.get_all_committees()

@router.get("/committee/{committee_id}", response_model=schemas.CommitteeOut)
def get_committee(committee_id: int, service: service.CommitteeService = Depends(get_service)):
    return service.get_committee(committee_id)

@router.post("/committee/", response_model=schemas.CommitteeOut, status_code=status.HTTP_201_CREATED)
def create_committee(data: schemas.CommitteeCreate, service: service.CommitteeService = Depends(get_service)):
    return service.create_committee(data)

@router.put("/committee/{committee_id}", response_model=schemas.CommitteeOut)
def update_committee(committee_id: int, data: schemas.CommitteeUpdate, service: service.CommitteeService = Depends(get_service)):
    return service.update_committee(committee_id, data)

@router.delete("/committee/{committee_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_committee(committee_id: int, service: service.CommitteeService = Depends(get_service)):
    service.delete_committee(committee_id)

######################################### committee_members ###############################

def get_service(db: Session = Depends(get_db)) -> service.CommitteeMemberService:
    return service.CommitteeMemberService(db)

@router.get("/committee_member/", response_model=list[schemas.CommitteeMember])
def list_members(service: service.CommitteeMemberService = Depends(get_service)):
    return service.get_all_members()

@router.get("/committee_member/{member_id}", response_model=schemas.CommitteeMember)
def get_member(member_id: int, service: service.CommitteeMemberService = Depends(get_service)):
    return service.get_member(member_id)

@router.post("/committee_member/", response_model=schemas.CommitteeMember, status_code=status.HTTP_201_CREATED)
def create_member(data: schemas.CommitteeMemberCreate, service: service.CommitteeMemberService = Depends(get_service)):
    return service.create_member(data)

@router.put("/committee_member/{member_id}", response_model=schemas.CommitteeMember)
def update_member(member_id: int, data: schemas.CommitteeMemberCreate, service: service.CommitteeMemberService = Depends(get_service)):
    return service.update_member(member_id, data)

@router.delete("/committee_member/{member_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_member(member_id: int, service: service.CommitteeMemberService = Depends(get_service)):
    service.delete_member(member_id)

######################################### principal ###############################

def get_service(db: Session = Depends(get_db)) -> service.PrincipalService:
    return service.PrincipalService(db)

@router.get("/principal/", response_model=list[schemas.PrincipalOut])
def list_principals(service: service.PrincipalService = Depends(get_service)):
    return service.get_all()

@router.get("/principal/{principal_id}", response_model=schemas.PrincipalOut)
def get_principal(principal_id: int, service: service.PrincipalService = Depends(get_service)):
    return service.get_one(principal_id)

@router.post("/principal/", response_model=schemas.PrincipalOut, status_code=status.HTTP_201_CREATED)
def create_principal(data: schemas.PrincipalCreate, service: service.PrincipalService = Depends(get_service)):
    return service.create(data)

@router.put("/principal/{principal_id}", response_model=schemas.PrincipalOut)
def update_principal(principal_id: int, data: schemas.PrincipalUpdate, service: service.PrincipalService = Depends(get_service)):
    return service.update(principal_id, data)

@router.delete("/principal/{principal_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_principal(principal_id: int, service: service.PrincipalService = Depends(get_service)):
    service.delete(principal_id)

############################## subjects ###############################

def get_subject_service(db: Session = Depends(get_db)) -> service.SubjectService:
    return service.SubjectService(db)

@router.get("/subject/", response_model=list[schemas.SubjectOut])
def list_subjects(service: service.SubjectService = Depends(get_subject_service)):
    return service.get_all()

@router.get("/subject/{subject_id}", response_model=schemas.SubjectOut)
def get_subject(subject_id: int, service: service.SubjectService = Depends(get_subject_service)):
    return service.get_one(subject_id)

@router.post("/subject/", response_model=schemas.SubjectOut, status_code=status.HTTP_201_CREATED)
def create_subject(subject: schemas.SubjectCreate, service: service.SubjectService = Depends(get_subject_service)):
    return service.create(subject)

@router.put("/subject/{subject_id}", response_model=schemas.SubjectOut)
def update_subject(subject_id: int, subject: schemas.SubjectUpdate, service: service.SubjectService = Depends(get_subject_service)):
    return service.update(subject_id, subject)

@router.delete("/subject/{subject_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_subject(subject_id: int, service: service.SubjectService = Depends(get_subject_service)):
    service.delete(subject_id)