from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .schemas import *
from .service import *
from db.database import get_db
from . import service
from . repository import *
from . models import *

router = APIRouter(tags=["Syllabus_Assignment"])

################################### Syllabus_Unit ################################

@router.post("/syllabus_asignment/", response_model=schemas.SyllabusUnitResponse)
def create_syllabus_unit(
    unit_data: schemas.SyllabusUnitCreate,
    db: Session = Depends(get_db)
):
    svc = service.SyllabusUnitService(db)
    return svc.create_syllabus_unit(unit_data)

@router.get("/syllabus_asignment/", response_model=list[schemas.SyllabusUnitResponse])
def list_units(db: Session = Depends(get_db)):
    svc = service.SyllabusUnitService(db)
    return svc.get_all_units()

@router.get("/syllabus_asignment/{unit_id}", response_model=schemas.SyllabusUnitResponse)
def get_unit(unit_id: int, db: Session = Depends(get_db)):
    svc = service.SyllabusUnitService(db)
    unit = svc.get_unit_by_id(unit_id)
    if not unit:
        raise HTTPException(status_code=404, detail="Unit not found")
    return unit

@router.delete("/syllabus_asignment/{unit_id}", response_model=schemas.SyllabusUnitResponse)
def delete_unit(unit_id: int, db: Session = Depends(get_db)):
    svc = service.SyllabusUnitService(db)
    deleted = svc.delete_unit(unit_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Unit not found")
    return deleted

############################## Topic ############################

@router.post("/topic/", response_model=schemas.TopicResponse)
def create_topic(topic: schemas.TopicCreate, db: Session = Depends(get_db)):
    service = TopicService(db)
    return service.create_topic(topic)

@router.get("/topic/", response_model=list[schemas.TopicResponse])
def get_all_topics(db: Session = Depends(get_db)):
    service = TopicService(db)
    return service.get_all_topics()

@router.get("/topic/{topic_id}", response_model=schemas.TopicResponse)
def get_topic_by_id(topic_id: int, db: Session = Depends(get_db)):
    service = TopicService(db)
    return service.get_topic_by_id(topic_id)

@router.delete("/topic/{topic_id}")
def delete_topic(topic_id: int, db: Session = Depends(get_db)):
    service = TopicService(db)
    return service.delete_topic(topic_id)

############################ Assignment Strategy ###########################

@router.post("/assignment_strategy/", response_model=schemas.AssignmentStrategyOut)
def create_strategy(strategy: schemas.AssignmentStrategyCreate, db: Session = Depends(get_db)):
    return service.AssignmentStrategyService(db).create(strategy)

@router.get("/assignment_strategy/", response_model=list[schemas.AssignmentStrategyOut])
def get_all_strategies(db: Session = Depends(get_db)):
    return service.AssignmentStrategyService(db).get_all()

@router.get("/assignment_strategy/{strategy_id}", response_model=schemas.AssignmentStrategyOut)
def get_strategy_by_id(strategy_id: int, db: Session = Depends(get_db)):
    strategy = service.AssignmentStrategyService(db).get_by_id(strategy_id)
    if not strategy:
        raise HTTPException(status_code=404, detail="Assignment strategy not found")
    return strategy

@router.put("/assignment_strategy/{strategy_id}", response_model=schemas.AssignmentStrategyOut)
def update_strategy(strategy_id: int, strategy_data: schemas.AssignmentStrategyCreate, db: Session = Depends(get_db)):
    return service.AssignmentStrategyService(db).update(strategy_id, strategy_data)

@router.delete("/assignment_strategy/{strategy_id}")
def delete_strategy(strategy_id: int, db: Session = Depends(get_db)):
    return service.AssignmentStrategyService(db).delete(strategy_id)

################################# Reference Study Material ##########################

@router.post("/reference-study-material/", response_model=schemas.ReferenceStudyMaterial, status_code=status.HTTP_201_CREATED)
def create_reference_study_material(
    reference_study_material: schemas.ReferenceStudyMaterialCreate,
    db: Session = Depends(get_db)
):
    service = ReferenceStudyMaterialService(db)
    return service.create_reference_study_material(reference_study_material)


@router.get("/reference-study-material/", response_model=List[schemas.ReferenceStudyMaterial])
def get_all_reference_study_materials(db: Session = Depends(get_db)):
    service = ReferenceStudyMaterialService(db)
    return db.query(ReferenceStudyMaterial).all()

@router.get("/reference-study-material/by-topic/{topic_id}", response_model=List[schemas.ReferenceStudyMaterial])
def get_reference_study_material_by_topic(topic_id: int, db: Session = Depends(get_db)):
    service = ReferenceStudyMaterialService(db)
    return service.get_reference_study_material_by_topic(topic_id)


@router.get("/reference-study-material/{reference_study_material_id}", response_model=schemas.ReferenceStudyMaterial)
def get_reference_study_material_by_id(reference_study_material_id: int, db: Session = Depends(get_db)):
    service = ReferenceStudyMaterialService(db)
    material = service.get_reference_study_material_by_id(reference_study_material_id)
    if not material:
        raise HTTPException(status_code=404, detail="Reference Study Material not found")
    return material


@router.put("/reference-study-material/{reference_study_material_id}", response_model=schemas.ReferenceStudyMaterial)
def update_reference_study_material(
    reference_study_material_id: int,
    updated_data: schemas.ReferenceStudyMaterialCreate,
    db: Session = Depends(get_db)
):
    service = ReferenceStudyMaterialService(db)
    db_obj = service.get_reference_study_material_by_id(reference_study_material_id)
    if not db_obj:
        raise HTTPException(status_code=404, detail="Reference Study Material not found")

    for field, value in updated_data.dict().items():
        setattr(db_obj, field, value)
    db.commit()
    db.refresh(db_obj)
    return db_obj


@router.delete("/reference-study-material/{reference_study_material_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_reference_study_material(reference_study_material_id: int, db: Session = Depends(get_db)):
    service = ReferenceStudyMaterialService(db)
    db_obj = service.get_reference_study_material_by_id(reference_study_material_id)
    if not db_obj:
        raise HTTPException(status_code=404, detail="Reference Study Material not found")
    db.delete(db_obj)
    db.commit()