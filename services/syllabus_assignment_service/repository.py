from sqlalchemy.orm import Session
from . models import *
from . schemas import *
from . import models, schemas
from fastapi import HTTPException
from services.master_service.models import *

################################### Syllabus_Unit ################################

class SyllabusUnitRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, syllabus_unit: SyllabusUnitCreate):
        # Validate if syllabus_id exists in the Syllabus table
        syllabus = self.db.query(Syllabus).filter(Syllabus.id == syllabus_unit.syllabus_id).first()
        if not syllabus:
            # If syllabus_id does not exist, raise an HTTPException
            raise HTTPException(status_code=400, detail="Invalid syllabus_id. Please provide a valid Syllabus ID.")

        # If syllabus_id is valid, proceed to create SyllabusUnit
        db_obj = SyllabusUnit(**syllabus_unit.dict())
        self.db.add(db_obj)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def get_all(self):
        return self.db.query(models.SyllabusUnit).all()

    def get_by_id(self, unit_id: int):
        return self.db.query(models.SyllabusUnit).filter(models.SyllabusUnit.id == unit_id).first()

    def delete(self, unit_id: int):
        db_obj = self.get_by_id(unit_id)
        if db_obj:
            self.db.delete(db_obj)
            self.db.commit()
        return db_obj
    
############################### Topic #############################

class TopicRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, topic: schemas.TopicCreate):
        syllabus_unit = self.db.query(SyllabusUnit).filter(SyllabusUnit.id == topic.syllabus_unit_id).first()
        if not syllabus_unit:
            raise HTTPException(status_code=400, detail="give a valid syllabus_unit_id")

        db_obj = Topic(**topic.dict())
        self.db.add(db_obj)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def get_all(self):
        return self.db.query(Topic).all()

    def get_by_id(self, topic_id: int):
        topic = self.db.query(Topic).filter(Topic.id == topic_id).first()
        if not topic:
            raise HTTPException(status_code=404, detail="Topic not found")
        return topic

    def delete(self, topic_id: int):
        topic = self.get_by_id(topic_id)
        self.db.delete(topic)
        self.db.commit()
        return {"message": "Topic deleted successfully"}
    
############################ Assignment Strategy ###########################

class AssignmentStrategyRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, strategy: schemas.AssignmentStrategyCreate):
        db_strategy = models.AssignmentStrategy(**strategy.dict())
        self.db.add(db_strategy)
        self.db.commit()
        self.db.refresh(db_strategy)
        return db_strategy

    def get_all(self):
        return self.db.query(models.AssignmentStrategy).all()

    def get_by_id(self, strategy_id: int):
        return self.db.query(models.AssignmentStrategy).filter(models.AssignmentStrategy.id == strategy_id).first()

    def update(self, strategy_id: int, strategy_data: schemas.AssignmentStrategyCreate):
        db_strategy = self.get_by_id(strategy_id)
        if not db_strategy:
            raise HTTPException(status_code=404, detail="Assignment strategy not found")

        for key, value in strategy_data.dict().items():
            setattr(db_strategy, key, value)

        self.db.commit()
        self.db.refresh(db_strategy)
        return db_strategy

    def delete(self, strategy_id: int):
        db_strategy = self.get_by_id(strategy_id)
        if not db_strategy:
            raise HTTPException(status_code=404, detail="Assignment strategy not found")
        self.db.delete(db_strategy)
        self.db.commit()
        return {"detail": "Assignment strategy deleted"}
    
################################# Reference Study Material ##########################

class ReferenceStudyMaterialRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, reference_study_material: schemas.ReferenceStudyMaterialCreate):
        db_obj = models.ReferenceStudyMaterial(**reference_study_material.dict())
        self.db.add(db_obj)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def get_by_topic_id(self, topic_id: int):
        return self.db.query(models.ReferenceStudyMaterial).filter(models.ReferenceStudyMaterial.topic_id == topic_id).all()

    def get_by_id(self, reference_study_material_id: int):
        return self.db.query(models.ReferenceStudyMaterial).filter(models.ReferenceStudyMaterial.id == reference_study_material_id).first()