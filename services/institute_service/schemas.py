from pydantic import BaseModel,EmailStr
from typing import Optional
from datetime import date

################################# institute_staff ################################

class InstituteStaffBase(BaseModel):
    name: str
    designation_id: int

class InstituteStaffCreate(InstituteStaffBase):
    pass

class InstituteStaffOut(InstituteStaffBase):
    id: int

    class Config:
        from_attributes = True
        
################################ institute_profile ################################

class InstituteProfileBase(BaseModel):
    name: str
    address: str
    contact_phone: str
    contact_email: EmailStr
    website: Optional[str] = None
    social_media_link: Optional[str] = None
    logo: Optional[str] = None
    affiliation_details: Optional[str] = None
    vision_mission: Optional[str] = None
    founder_name: Optional[str] = None
    history: Optional[str] = None

class InstituteProfileCreate(InstituteProfileBase):
    pass

class InstituteProfileUpdate(InstituteProfileBase):
    pass

class InstituteProfileOut(InstituteProfileBase):
    id: int

    class Config:
        from_attributes = True

################################ COMMITTEE ################################

class CommitteeBase(BaseModel):
    name: str
    category: str
    description: Optional[str] = None

class CommitteeCreate(CommitteeBase):
    pass

class CommitteeUpdate(CommitteeBase):
    pass

class CommitteeOut(CommitteeBase):
    id: int

    class Config:
        from_attributes = True

################################ committee_members ################################

class CommitteeMemberBase(BaseModel):
    role: str
    committee_id: int

class CommitteeMemberCreate(CommitteeMemberBase):
    pass

class CommitteeMember(CommitteeMemberBase):
    id: int
    # committee: Committee
    class Config:
        from_attributes = True

############################### principal ################################

class PrincipalBase(BaseModel):
    name: str
    email: EmailStr
    tenure_start: date
    tenure_end: Optional[date] = None
    achievements: Optional[str] = None
    is_active: Optional[bool] = True

class PrincipalCreate(PrincipalBase):
    pass

class PrincipalUpdate(PrincipalBase):
    pass

class PrincipalOut(PrincipalBase):
    id: int

    class Config:
        from_attributes = True

################################ subjects ################################

class SubjectBase(BaseModel):
    name: str
    code: str
    credits: Optional[int] = 3
    department_id: int

class SubjectCreate(SubjectBase):
    pass

class SubjectUpdate(SubjectBase):
    pass

class SubjectOut(SubjectBase):
    id: int

    class Config:
        from_attributes = True