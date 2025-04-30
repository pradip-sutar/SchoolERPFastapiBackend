from services.timetable_service import repository
from . repository import *
from . import schemas , models , routes

######################## timeTable #####################

class TimeTableService:

    def __init__(self, db: Session):
        self.repo = repository.TimeTableRepository(db)

    def get_all(self):
        return self.repo.get_all()

    def get_by_id(self, timetable_id: int):
        return self.repo.get_by_id(timetable_id)

    def create(self, timetable_data: schemas.TimeTableCreate):
        return self.repo.create(timetable_data)

    def update(self, timetable_id: int, timetable_data: schemas.TimeTableUpdate):
        return self.repo.update(timetable_id, timetable_data)

    def delete(self, timetable_id: int):
        return self.repo.delete(timetable_id)
    
################################ period slot ###########################

class PeriodSlotService:
    def __init__(self, repository: PeriodSlotRepository):
        self.repository = repository

    async def create_slot(self, data: schemas.PeriodSlotCreate):
        return await self.repository.create(data)

    async def get_slot(self, slot_id: int):
        return await self.repository.get(slot_id)

    async def get_all_slots(self):
        return await self.repository.get_all()

    async def update_slot(self, slot_id: int, data: schemas.PeriodSlotCreate):
        return await self.repository.update(slot_id, data)

    async def delete_slot(self, slot_id: int):
        return await self.repository.delete(slot_id)

############################ class Timetable ##############################

class ClassTimetableService:
    def __init__(self, db: Session):
        self.repo = ClassTimetableRepository(db)

    def create_timetable(self, request: schemas.CreateClassTimetable):
        return self.repo.create(request)

    def get_all_timetables(self):
        return self.repo.get_all()

    def get_timetable(self, timetable_id: int):
        return self.repo.get_by_id(timetable_id)

    def update_timetable(self, timetable_id: int, request: schemas.UpdateClassTimetable):
        return self.repo.update(timetable_id, request)

    def delete_timetable(self, timetable_id: int):
        return self.repo.delete(timetable_id)