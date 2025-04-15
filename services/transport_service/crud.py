from sqlalchemy.orm import Session
from . import models, schemas

######################## Add Route  #########################

def create_route(db: Session, route: schemas.AddRouteCreate):
    db_route = models.AddRoute(**route.dict())
    db.add(db_route)
    db.commit()
    db.refresh(db_route)
    return db_route

def get_route(db: Session, route_id: int):
    return db.query(models.AddRoute).filter(models.AddRoute.id == route_id).first()

def get_all_routes(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.AddRoute).offset(skip).limit(limit).all()

def update_route(db: Session, route_id: int, route: schemas.AddRouteUpdate):
    db_route = get_route(db, route_id)
    if not db_route:
        return None
    for key, value in route.dict(exclude_unset=True).items():
        setattr(db_route, key, value)
    db.commit()
    db.refresh(db_route)
    return db_route

def delete_route(db: Session, route_id: int):
    db_route = get_route(db, route_id)
    if not db_route:
        return None
    db.delete(db_route)
    db.commit()
    return db_route
######################## add_stop #########################


def create_stopage(db: Session, stopage: schemas.AddStopageCreate):
    db_stopage = models.AddStopage(**stopage.dict())
    db.add(db_stopage)
    db.commit()
    db.refresh(db_stopage)
    return db_stopage

def get_stopage(db: Session, stopage_id: int):
    return db.query(models.AddStopage).filter(models.AddStopage.id == stopage_id).first()

def get_all_stopages(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.AddStopage).offset(skip).limit(limit).all()

def update_stopage(db: Session, stopage_id: int, stopage: schemas.AddStopageUpdate):
    db_stopage = get_stopage(db, stopage_id)
    if not db_stopage:
        return None
    for key, value in stopage.dict(exclude_unset=True).items():
        setattr(db_stopage, key, value)
    db.commit()
    db.refresh(db_stopage)
    return db_stopage

def delete_stopage(db: Session, stopage_id: int):
    db_stopage = get_stopage(db, stopage_id)
    if not db_stopage:
        return None
    db.delete(db_stopage)
    db.commit()
    return db_stopage

######################## add_price_per_stopage #########################

def create_price_per_stopage(db: Session, data: schemas.AddPricePerStopageCreate):
    entry = models.AddPricePerStopage(**data.dict())
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return entry

def get_price_per_stopage(db: Session, id: int):
    return db.query(models.AddPricePerStopage).filter(models.AddPricePerStopage.id == id).first()

def get_all_price_per_stopages(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.AddPricePerStopage).offset(skip).limit(limit).all()

def update_price_per_stopage(db: Session, id: int, data: schemas.AddPricePerStopageUpdate):
    entry = get_price_per_stopage(db, id)
    if not entry:
        return None
    for key, value in data.dict(exclude_unset=True).items():
        setattr(entry, key, value)
    db.commit()
    db.refresh(entry)
    return entry

def delete_price_per_stopage(db: Session, id: int):
    entry = get_price_per_stopage(db, id)
    if not entry:
        return None
    db.delete(entry)
    db.commit()
    return entry
