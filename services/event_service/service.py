from sqlalchemy.orm import Session
from . repository import *
from . schemas import *
from . import schemas, service

######################################3 event history ###############################

class EventHistoryService:
    def __init__(self, db: Session):
        self.repo = EventHistoryRepository(db)

    def get_all_histories(self):
        return self.repo.get_all()

    def get_history_by_id(self, history_id: int):
        return self.repo.get_by_id(history_id)

    def create_event_history(self, event_data: schemas.EventHistoryCreate):
        return self.repo.create(event_data)

    def update_event_history(self, history_id: int, update_data: schemas.EventHistoryUpdate):
        return self.repo.update(history_id, update_data)

    def delete_event_history(self, history_id: int):
        return self.repo.delete(history_id)
    
############################# event paticipants #################################

class EventParticipantService:
    def __init__(self, db: Session):
        self.repo = EventParticipantRepository(db)

    def create_participant(self, data: schemas.EventParticipantCreate):
        return self.repo.create(data)

    def list_participants(self):
        return self.repo.get_all()

    def get_participant(self, participant_id: int):
        return self.repo.get_by_id(participant_id)

    def update_participant(self, participant_id: int, data: schemas.EventParticipantUpdate):
        return self.repo.update(participant_id, data)

    def delete_participant(self, participant_id: int):
        return self.repo.delete(participant_id)