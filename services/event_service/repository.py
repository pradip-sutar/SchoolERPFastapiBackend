from sqlalchemy.orm import Session
from . models import *
from . schemas import *
from . import models, schemas

######################################3 event history ###############################

class EventHistoryRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.EventHistory).all()

    def get_by_id(self, event_history_id: int):
        return self.db.query(models.EventHistory).filter(models.EventHistory.id == event_history_id).first()

    def create(self, event_history: schemas.EventHistoryCreate):
        db_event_history = models.EventHistory(**event_history.dict())
        self.db.add(db_event_history)
        self.db.commit()
        self.db.refresh(db_event_history)
        return db_event_history

    def update(self, event_history_id: int, updated_data: schemas.EventHistoryUpdate):
        db_event_history = self.get_by_id(event_history_id)
        if not db_event_history:
            return None
        for key, value in updated_data.dict(exclude_unset=True).items():
            setattr(db_event_history, key, value)
        self.db.commit()
        self.db.refresh(db_event_history)
        return db_event_history

    def delete(self, event_history_id: int):
        db_event_history = self.get_by_id(event_history_id)
        if not db_event_history:
            return None
        self.db.delete(db_event_history)
        self.db.commit()
        return db_event_history

############################# event paticipants #################################

class EventParticipantRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, participant_data: schemas.EventParticipantCreate):
        obj = models.EventParticipant(**participant_data.dict())
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def get_all(self):
        return self.db.query(models.EventParticipant).all()

    def get_by_id(self, participant_id: int):
        return self.db.query(models.EventParticipant).filter(models.EventParticipant.id == participant_id).first()

    def update(self, participant_id: int, data: schemas.EventParticipantUpdate):
        participant = self.get_by_id(participant_id)
        if not participant:
            return None
        for key, value in data.dict(exclude_unset=True).items():
            setattr(participant, key, value)
        self.db.commit()
        self.db.refresh(participant)
        return participant

    def delete(self, participant_id: int):
        participant = self.get_by_id(participant_id)
        if not participant:
            return None
        self.db.delete(participant)
        self.db.commit()
        return participant