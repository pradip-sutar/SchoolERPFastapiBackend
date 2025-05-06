from fastapi import HTTPException
from sqlalchemy.orm import Session
from .repository import *
from . import schemas

##################### Add Route  #########################

class AddRouteService:
    def __init__(self, db: Session):
        self.repo = AddRouteRepository(db)

    def get_all(self):
        return self.repo.get_all()

    def get_one(self, route_id: int):
        route = self.repo.get_by_id(route_id)
        if not route:
            raise HTTPException(status_code=404, detail="Route not found")
        return route

    def create(self, route_data: schemas.AddRouteCreate):
        return self.repo.create(route_data)

    def update(self, route_id: int, route_data: schemas.AddRouteUpdate):
        updated = self.repo.update(route_id, route_data)
        if not updated:
            raise HTTPException(status_code=404, detail="Route not found")
        return updated

    def delete(self, route_id: int):
        deleted = self.repo.delete(route_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Route not found")
        return deleted

######################### add_stop #########################

class AddStopageService:
    def __init__(self, db: Session):
        self.repo = AddStopageRepository(db)

    def get_all(self):
        return self.repo.get_all()

    def get_one(self, stopage_id: int):
        stopage = self.repo.get_by_id(stopage_id)
        if not stopage:
            raise HTTPException(status_code=404, detail="Stopage not found")
        return stopage

    def create(self, stopage_data: schemas.AddStopageCreate):
        return self.repo.create(stopage_data)

    def update(self, stopage_id: int, stopage_data: schemas.AddStopageUpdate):
        updated = self.repo.update(stopage_id, stopage_data)
        if not updated:
            raise HTTPException(status_code=404, detail="Stopage not found")
        return updated

    def delete(self, stopage_id: int):
        deleted = self.repo.delete(stopage_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Stopage not found")
        return deleted
    
########################### add_price_per_stopage #########################

class AddPricePerStopageService:
    def __init__(self, db: Session):
        self.repo = AddPricePerStopageRepository(db)

    def get_all(self):
        return self.repo.get_all()

    def get_one(self, id: int):
        result = self.repo.get_by_id(id)
        if not result:
            raise HTTPException(status_code=404, detail="Price entry not found")
        return result

    def create(self, data: schemas.AddPricePerStopageCreate):
        return self.repo.create(data)

    def update(self, id: int, data: schemas.AddPricePerStopageUpdate):
        updated = self.repo.update(id, data)
        if not updated:
            raise HTTPException(status_code=404, detail="Price entry not found")
        return updated

    def delete(self, id: int):
        deleted = self.repo.delete(id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Price entry not found")
        return deleted