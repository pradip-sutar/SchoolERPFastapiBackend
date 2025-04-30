from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import update, delete
from . import models, schemas
from sqlalchemy.orm import Session

######################## TimeTable ######################

class TimeTableRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.TimeTable).all()

    def get_by_id(self, timetable_id: int):
        return self.db.query(models.TimeTable).filter(models.TimeTable.id == timetable_id).first()

    def create(self, timetable: schemas.TimeTableCreate):
        new_tt = models.TimeTable(**timetable.dict())
        self.db.add(new_tt)
        self.db.commit()
        self.db.refresh(new_tt)
        return new_tt

    def update(self, timetable_id: int, timetable: schemas.TimeTableUpdate):
        db_tt = self.get_by_id(timetable_id)
        if not db_tt:
            return None
        for key, value in timetable.dict(exclude_unset=True).items():
            setattr(db_tt, key, value)
        self.db.commit()
        self.db.refresh(db_tt)
        return db_tt

    def delete(self, timetable_id: int):
        db_tt = self.get_by_id(timetable_id)
        if not db_tt:
            return None
        self.db.delete(db_tt)
        self.db.commit()
        return db_tt

##################### period slot #######################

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

########################### class TimeTabale ##########################

class ClassTimetableRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, request: schemas.CreateClassTimetable):
        timetable = models.ClassTimetable(**request.dict())
        self.db.add(timetable)
        self.db.commit()
        self.db.refresh(timetable)
        return timetable

    def get_all(self):
        return self.db.query(models.ClassTimetable).all()

    def get_by_id(self, timetable_id: int):
        return self.db.query(models.ClassTimetable).filter(models.ClassTimetable.id == timetable_id).first()

    def update(self, timetable_id: int, request: schemas.UpdateClassTimetable):
        timetable = self.get_by_id(timetable_id)
        if timetable:
            for key, value in request.dict().items():
                setattr(timetable, key, value)
            self.db.commit()
            self.db.refresh(timetable)
        return timetable

    def delete(self, timetable_id: int):
        timetable = self.get_by_id(timetable_id)
        if timetable:
            self.db.delete(timetable)
            self.db.commit()
        return timetable