from typing import List
from fastapi import APIRouter, Depends, HTTPException,status
from sqlalchemy.orm import Session
from services.event_service import schemas
from . service import *
from . schemas import *
from db.database import get_db  # Assuming you have a database dependency
from . import schemas, service

######################################3 event history ###############################

router = APIRouter(tags=["Event History"])

@router.get("/", response_model=List[schemas.EventHistory])
def get_all_histories(db: Session = Depends(get_db)):
    return service.EventHistoryService(db).get_all_histories()

@router.get("/{history_id}", response_model=schemas.EventHistory)
def get_event_history(history_id: int, db: Session = Depends(get_db)):
    history = service.EventHistoryService(db).get_history_by_id(history_id)
    if not history:
        raise HTTPException(status_code=404, detail="Event history not found")
    return history

@router.post("/", response_model=schemas.EventHistory, status_code=status.HTTP_201_CREATED)
def create_event_history(event_history: schemas.EventHistoryCreate, db: Session = Depends(get_db)):
    return service.EventHistoryService(db).create_event_history(event_history)

@router.put("/{history_id}", response_model=schemas.EventHistory)
def update_event_history(history_id: int, event_history: schemas.EventHistoryUpdate, db: Session = Depends(get_db)):
    updated = service.EventHistoryService(db).update_event_history(history_id, event_history)
    if not updated:
        raise HTTPException(status_code=404, detail="Event history not found")
    return updated

@router.delete("/{history_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_event_history(history_id: int, db: Session = Depends(get_db)):
    deleted = service.EventHistoryService(db).delete_event_history(history_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Event history not found")
    
############################# event paticipants #################################

@router.post("/participants/", response_model=schemas.EventParticipantRead)
def create_participant(data: schemas.EventParticipantCreate, db: Session = Depends(get_db)):
    return service.EventParticipantService(db).create_participant(data)

@router.get("/participants/", response_model=list[schemas.EventParticipantRead])
def list_participants(db: Session = Depends(get_db)):
    return service.EventParticipantService(db).list_participants()

@router.get("/participants/{participant_id}", response_model=schemas.EventParticipantRead)
def get_participant(participant_id: int, db: Session = Depends(get_db)):
    participant = service.EventParticipantService(db).get_participant(participant_id)
    if not participant:
        raise HTTPException(status_code=404, detail="Participant not found")
    return participant

@router.put("/participants/{participant_id}", response_model=schemas.EventParticipantRead)
def update_participant(participant_id: int, data: schemas.EventParticipantUpdate, db: Session = Depends(get_db)):
    updated = service.EventParticipantService(db).update_participant(participant_id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Participant not found")
    return updated

@router.delete("/participants/{participant_id}", response_model=dict)
def delete_participant(participant_id: int, db: Session = Depends(get_db)):
    deleted = service.EventParticipantService(db).delete_participant(participant_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Participant not found")
    return {"detail": "Participant deleted successfully"}