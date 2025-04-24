from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import update, delete
from . import models, schemas

class PeriodSlotRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, slot_data: schemas.PeriodSlotCreate):
        slot = models.PeriodSlot(**slot_data.dict())
        self.db.add(slot)
        self.db.commit()
        self.db.refresh(slot)
        return slot

    async def get(self, slot_id: int):
        result = self.db.execute(select(models.PeriodSlot).where(models.PeriodSlot.id == slot_id))
        return result.scalar_one_or_none()

    async def get_all(self):
        result = self.db.execute(select(models.PeriodSlot))
        return result.scalars().all()

    async def update(self, slot_id: int, update_data: schemas.PeriodSlotCreate):
        result = self.db.execute(select(models.PeriodSlot).where(models.PeriodSlot.id == slot_id))
        slot = result.scalar_one_or_none()
        if not slot:
            return None
        for key, value in update_data.dict(exclude_unset=True).items():
            setattr(slot, key, value)
        self.db.commit()
        self.db.refresh(slot)
        return slot

    async def delete(self, slot_id: int):
        result = self.db.execute(select(models.PeriodSlot).where(models.PeriodSlot.id == slot_id))
        slot = result.scalar_one_or_none()
        if not slot:
            return None
        self.db.delete(slot)
        self.db.commit()
        return slot

class TimetableRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_timetable_entry(self, entry: schemas.TimetableEntryCreate):
        db_entry = models.TimetableEntry(**entry.dict())
        self.db.add(db_entry)
        self.db.commit()
        self.db.refresh(db_entry)
        return db_entry

    async def get_timetable_entry(self, entry_id: int):
        result = self.db.execute(select(models.TimetableEntry).where(models.TimetableEntry.id == entry_id))
        return result.scalar_one_or_none()

    async def get_all_entries(self):
        result = self.db.execute(select(models.TimetableEntry))
        return result.scalars().all()

    async def update_timetable_entry(self, entry_id: int, update_data: schemas.TimetableEntryUpdate):
        result = self.db.execute(select(models.TimetableEntry).where(models.TimetableEntry.id == entry_id))
        db_entry = result.scalar_one_or_none()
        if not db_entry:
            return None

        for key, value in update_data.dict(exclude_unset=True).items():
            setattr(db_entry, key, value)

        self.db.commit()
        self.db.refresh(db_entry)
        return db_entry

    async def delete_timetable_entry(self, entry_id: int):
        result = self.db.execute(select(models.TimetableEntry).where(models.TimetableEntry.id == entry_id))
        db_entry = result.scalar_one_or_none()
        if not db_entry:
            return None

        self.db.delete(db_entry)
        self.db.commit()
        return db_entry
