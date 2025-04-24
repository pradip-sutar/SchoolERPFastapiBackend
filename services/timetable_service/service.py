from .repository import *
from . import schemas , models , routes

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

class TimetableService:
    def __init__(self, repository: TimetableRepository):
        self.repository = repository

    async def create_entry(self, entry_data: schemas.TimetableEntryCreate):
        return await self.repository.create_timetable_entry(entry_data)

    async def get_entry_by_id(self, entry_id: int):
        return await self.repository.get_timetable_entry(entry_id)

    async def list_entries(self):
        return await self.repository.get_all_entries()

    async def update_entry(self, entry_id: int, update_data: schemas.TimetableEntryUpdate):
        return await self.repository.update_timetable_entry(entry_id, update_data)

    async def delete_entry(self, entry_id: int):
        return await self.repository.delete_timetable_entry(entry_id)
