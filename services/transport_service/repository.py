from sqlalchemy.orm import Session
from . import models, schemas

#################### Add Route  #########################

class AddRouteRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.AddRoute).all()

    def get_by_id(self, route_id: int):
        return self.db.query(models.AddRoute).filter(models.AddRoute.id == route_id).first()

    def create(self, route_data: schemas.AddRouteCreate):
        route = models.AddRoute(**route_data.dict())
        self.db.add(route)
        self.db.commit()
        self.db.refresh(route)
        return route

    def update(self, route_id: int, route_data: schemas.AddRouteUpdate):
        route = self.get_by_id(route_id)
        if not route:
            return None
        for field, value in route_data.dict().items():
            setattr(route, field, value)
        self.db.commit()
        self.db.refresh(route)
        return route

    def delete(self, route_id: int):
        route = self.get_by_id(route_id)
        if not route:
            return None
        self.db.delete(route)
        self.db.commit()
        return route

######################### add_stop #########################

class AddStopageRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.AddStopage).all()

    def get_by_id(self, stopage_id: int):
        return self.db.query(models.AddStopage).filter(models.AddStopage.id == stopage_id).first()

    def create(self, stopage_data: schemas.AddStopageCreate):
        stopage = models.AddStopage(**stopage_data.dict())
        self.db.add(stopage)
        self.db.commit()
        self.db.refresh(stopage)
        return stopage

    def update(self, stopage_id: int, stopage_data: schemas.AddStopageUpdate):
        stopage = self.get_by_id(stopage_id)
        if not stopage:
            return None
        for field, value in stopage_data.dict().items():
            setattr(stopage, field, value)
        self.db.commit()
        self.db.refresh(stopage)
        return stopage

    def delete(self, stopage_id: int):
        stopage = self.get_by_id(stopage_id)
        if not stopage:
            return None
        self.db.delete(stopage)
        self.db.commit()
        return stopage
    
########################### add_price_per_stopage #########################

class AddPricePerStopageRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.AddPricePerStopage).all()

    def get_by_id(self, id: int):
        return self.db.query(models.AddPricePerStopage).filter(models.AddPricePerStopage.id == id).first()

    def create(self, data: schemas.AddPricePerStopageCreate):
        price_entry = models.AddPricePerStopage(**data.dict())
        self.db.add(price_entry)
        self.db.commit()
        self.db.refresh(price_entry)
        return price_entry

    def update(self, id: int, data: schemas.AddPricePerStopageUpdate):
        price_entry = self.get_by_id(id)
        if not price_entry:
            return None
        for field, value in data.dict().items():
            setattr(price_entry, field, value)
        self.db.commit()
        self.db.refresh(price_entry)
        return price_entry

    def delete(self, id: int):
        price_entry = self.get_by_id(id)
        if not price_entry:
            return None
        self.db.delete(price_entry)
        self.db.commit()
        return price_entry