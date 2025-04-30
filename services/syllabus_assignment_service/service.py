from sqlalchemy.orm import Session
from . schemas import *
from . repository import *

################################### Syllabus_Unit ################################

class SyllabusUnitService:
    def __init__(self, db: Session):
        self.repo = SyllabusUnitRepository(db)

    def create_syllabus_unit(self, syllabus_unit: schemas.SyllabusUnitCreate):
        return self.repo.create(syllabus_unit)

    def get_all_units(self):
        return self.repo.get_all()

    def get_unit_by_id(self, unit_id: int):
        return self.repo.get_by_id(unit_id)

    def delete_unit(self, unit_id: int):
        return self.repo.delete(unit_id)
    
############################ Topic ###############################

class TopicService:
    def __init__(self, db: Session):
        self.repo = TopicRepository(db)

    def create_topic(self, topic: schemas.TopicCreate):
        return self.repo.create(topic)

    def get_all_topics(self):
        return self.repo.get_all()

    def get_topic_by_id(self, topic_id: int):
        return self.repo.get_by_id(topic_id)

    def delete_topic(self, topic_id: int):
        return self.repo.delete(topic_id)
    
############################ Assignment Strategy ###########################

class AssignmentStrategyService:
    def __init__(self, db: Session):
        self.repo = AssignmentStrategyRepository(db)

    def create(self, strategy: schemas.AssignmentStrategyCreate):
        return self.repo.create(strategy)

    def get_all(self):
        return self.repo.get_all()

    def get_by_id(self, strategy_id: int):
        return self.repo.get_by_id(strategy_id)

    def update(self, strategy_id: int, strategy_data: schemas.AssignmentStrategyCreate):
        return self.repo.update(strategy_id, strategy_data)

    def delete(self, strategy_id: int):
        return self.repo.delete(strategy_id)
    
################################# Reference Study Material ##########################

class ReferenceStudyMaterialService:
    def __init__(self, db: Session):
        self.repo = ReferenceStudyMaterialRepository(db)

    def create_reference_study_material(self, reference_study_material: schemas.ReferenceStudyMaterialCreate):
        return self.repo.create(reference_study_material)

    def get_reference_study_material_by_topic(self, topic_id: int):
        return self.repo.get_by_topic_id(topic_id)

    def get_reference_study_material_by_id(self, reference_study_material_id: int):
        return self.repo.get_by_id(reference_study_material_id)