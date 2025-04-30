from pydantic import BaseModel
from typing import Optional
from datetime import datetime

################################### Syllabus_Unit ################################

class SyllabusUnitBase(BaseModel):
    syllabus_id: int
    unit_no: int
    unit_name: str

class SyllabusUnitCreate(SyllabusUnitBase):
    pass

class SyllabusUnitResponse(SyllabusUnitBase):
    id: int

    class Config:
        from_attributes = True

################################ Topic ################################

class TopicBase(BaseModel):
    topic_number: int
    topic_name: str
    objective: str

class TopicCreate(TopicBase):
    syllabus_unit_id: int

class TopicResponse(TopicBase):
    id: int
    syllabus_unit_id: int

    class Config:
        from_attributes = True

############################ Assignment Strategy ###########################

class AssignmentStrategyBase(BaseModel):
    strategy_name: str
    description: Optional[str] = None
    evaluation_criteria: Optional[str] = None
    is_active: Optional[bool] = True

class AssignmentStrategyCreate(AssignmentStrategyBase):
    pass

class AssignmentStrategyOut(AssignmentStrategyBase):
    id: int
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

################################# Reference Study Material ##########################

class ReferenceStudyMaterialBase(BaseModel):
    title: str
    description: Optional[str] = None
    file_url: str
    topic_id: int

class ReferenceStudyMaterialCreate(ReferenceStudyMaterialBase):
    pass

class ReferenceStudyMaterial(ReferenceStudyMaterialBase):
    id: int
    created_at: datetime
    updated_at: Optional[str] = None

    class Config:
        from_attributes = True