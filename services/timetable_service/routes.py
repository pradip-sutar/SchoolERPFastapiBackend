from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from db.database import get_db  # replace with your own DB dependency
from . import schemas, service, repository
from sqlalchemy.orm import Session

router = APIRouter(tags=["Timetable"])

##################### Time Table #####################

@router.get("/timetable/", response_model=list[schemas.TimeTableOut])
def get_all_timetables(db: Session = Depends(get_db)):
    return service.TimeTableService(db).get_all()

@router.get("/timetable/{timetable_id}", response_model=schemas.TimeTableOut)
def get_timetable(timetable_id: int, db: Session = Depends(get_db)):
    result = service.TimeTableService(db).get_by_id(timetable_id)
    if not result:
        raise HTTPException(status_code=404, detail="Timetable not found")
    return result

@router.post("/timetable/", response_model=schemas.TimeTableOut, status_code=status.HTTP_201_CREATED)
def create_timetable(timetable: schemas.TimeTableCreate, db: Session = Depends(get_db)):
    return service.TimeTableService(db).create(timetable)

@router.put("/timetable/{timetable_id}", response_model=schemas.TimeTableOut)
def update_timetable(timetable_id: int, data: schemas.TimeTableUpdate, db: Session = Depends(get_db)):
    result = service.TimeTableService(db).update(timetable_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Timetable not found")
    return result

@router.delete("/timetable/{timetable_id}", response_model=schemas.TimeTableOut)
def delete_timetable(timetable_id: int, db: Session = Depends(get_db)):
    result = service.TimeTableService(db).delete(timetable_id)
    if not result:
        raise HTTPException(status_code=404, detail="Timetable not found")
    return result

################################## period slot ########################

def get_service(db: AsyncSession = Depends(get_db)):
    repo = repository.PeriodSlotRepository(db)
    return service.PeriodSlotService(repo)

@router.post("/periods/", response_model=schemas.PeriodSlotResponse)
async def create_slot(slot: schemas.PeriodSlotCreate, svc: service.PeriodSlotService = Depends(get_service)):
    return await svc.create_slot(slot)

@router.get("/periods/{slot_id}", response_model=schemas.PeriodSlotResponse)
async def get_slot(slot_id: int, svc: service.PeriodSlotService = Depends(get_service)):
    data = await svc.get_slot(slot_id)
    if not data:
        raise HTTPException(status_code=404, detail="Period slot not found")
    return data

@router.get("/periods/", response_model=list[schemas.PeriodSlotResponse])
async def get_all(svc: service.PeriodSlotService = Depends(get_service)):
    return await svc.get_all_slots()

@router.put("/periods/{slot_id}", response_model=schemas.PeriodSlotResponse)
async def update_slot(slot_id: int, data: schemas.PeriodSlotCreate, svc: service.PeriodSlotService = Depends(get_service)):
    updated = await svc.update_slot(slot_id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Period slot not found")
    return updated

@router.delete("/periods/{slot_id}")
async def delete_slot(slot_id: int, svc: service.PeriodSlotService = Depends(get_service)):
    deleted = await svc.delete_slot(slot_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Period slot not found")
    return {"detail": "Period slot deleted successfully"}

################################ class TimeTable ###########################

@router.post("/class-timetabel/", response_model=schemas.ShowClassTimetable)
def create(request: schemas.CreateClassTimetable, db: Session = Depends(get_db)):
    return service.ClassTimetableService(db).create_timetable(request)

@router.get("/lass-timetabel/", response_model=list[schemas.ShowClassTimetable])
def get_all(db: Session = Depends(get_db)):
    return service.ClassTimetableService(db).get_all_timetables()

@router.get("/lass-timetabel/{id}", response_model=schemas.ShowClassTimetable)
def get_one(id: int, db: Session = Depends(get_db)):
    timetable = service.ClassTimetableService(db).get_timetable(id)
    if not timetable:
        raise HTTPException(status_code=404, detail="Class Timetable not found")
    return timetable

@router.put("/lass-timetabel/lass-timetabel/{id}", response_model=schemas.ShowClassTimetable)
def update(id: int, request: schemas.UpdateClassTimetable, db: Session = Depends(get_db)):
    timetable = service.ClassTimetableService(db).update_timetable(id, request)
    if not timetable:
        raise HTTPException(status_code=404, detail="Class Timetable not found")
    return timetable

@router.delete("/lass-timetabel/{id}")
def delete(id: int, db: Session = Depends(get_db)):
    deleted = service.ClassTimetableService(db).delete_timetable(id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Class Timetable not found")
    return {"detail": "Deleted successfully"}