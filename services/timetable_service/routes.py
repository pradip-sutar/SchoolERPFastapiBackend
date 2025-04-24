from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from db.database import get_db  # replace with your own DB dependency
from . import schemas, service, repository

router = APIRouter(tags=["Timetable"])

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

# Dependency injection
def get_service(db: AsyncSession = Depends(get_db)):
    repo = repository.TimetableRepository(db)
    return service.TimetableService(repo)

@router.post("/time-table", response_model=schemas.TimetableEntryResponse)
async def create_entry(entry: schemas.TimetableEntryCreate, svc: service.TimetableService = Depends(get_service)):
    return await svc.create_entry(entry)

@router.get("/{entry_id}", response_model=schemas.TimetableEntryResponse)
async def get_entry(entry_id: int, svc: service.TimetableService = Depends(get_service)):
    db_entry = await svc.get_entry_by_id(entry_id)
    if not db_entry:
        raise HTTPException(status_code=404, detail="Timetable entry not found")
    return db_entry

@router.get("/", response_model=list[schemas.TimetableEntryResponse])
async def list_entries(svc: service.TimetableService = Depends(get_service)):
    return await svc.list_entries()

@router.put("/{entry_id}", response_model=schemas.TimetableEntryResponse)
async def update_entry(entry_id: int, update_data: schemas.TimetableEntryUpdate, svc: service.TimetableService = Depends(get_service)):
    updated = await svc.update_entry(entry_id, update_data)
    if not updated:
        raise HTTPException(status_code=404, detail="Timetable entry not found")
    return updated

@router.delete("/{entry_id}")
async def delete_entry(entry_id: int, svc: service.TimetableService = Depends(get_service)):
    deleted = await svc.delete_entry(entry_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Timetable entry not found")
    return {"detail": "Timetable entry deleted successfully"}
