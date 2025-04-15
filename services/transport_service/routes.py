from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from . import crud, schemas
from db.database import get_db  # adjust if different

#################### Add Route  #########################

router = APIRouter(tags=["Transport"])

@router.post("/route/", response_model=schemas.AddRouteOut)
def create(route: schemas.AddRouteCreate, db: Session = Depends(get_db)):
    return crud.create_route(db, route)

@router.get("/route/{route_id}", response_model=schemas.AddRouteOut)
def get(route_id: int, db: Session = Depends(get_db)):
    route = crud.get_route(db, route_id)
    if not route:
        raise HTTPException(status_code=404, detail="Route not found")
    return route

@router.get("/route/", response_model=list[schemas.AddRouteOut])
def get_all(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return crud.get_all_routes(db, skip, limit)

@router.put("/route/{route_id}", response_model=schemas.AddRouteOut)
def update(route_id: int, route: schemas.AddRouteUpdate, db: Session = Depends(get_db)):
    updated = crud.update_route(db, route_id, route)
    if not updated:
        raise HTTPException(status_code=404, detail="Route not found")
    return updated

@router.delete("/route/{route_id}", response_model=schemas.AddRouteOut)
def delete(route_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_route(db, route_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Route not found")
    return deleted

######################## add_stop #########################


@router.post("/", response_model=schemas.AddStopageOut)
def create_stopage(stopage: schemas.AddStopageCreate, db: Session = Depends(get_db)):
    return crud.create_stopage(db, stopage)

@router.get("/{stopage_id}", response_model=schemas.AddStopageOut)
def read_stopage(stopage_id: int, db: Session = Depends(get_db)):
    stopage = crud.get_stopage(db, stopage_id)
    if not stopage:
        raise HTTPException(status_code=404, detail="Stopage not found")
    return stopage

@router.get("/", response_model=list[schemas.AddStopageOut])
def read_all_stopages(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return crud.get_all_stopages(db, skip, limit)

@router.put("/{stopage_id}", response_model=schemas.AddStopageOut)
def update_stopage(stopage_id: int, stopage: schemas.AddStopageUpdate, db: Session = Depends(get_db)):
    updated = crud.update_stopage(db, stopage_id, stopage)
    if not updated:
        raise HTTPException(status_code=404, detail="Stopage not found")
    return updated

@router.delete("/{stopage_id}", response_model=schemas.AddStopageOut)
def delete_stopage(stopage_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_stopage(db, stopage_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Stopage not found")
    return deleted

########################## add_price_per_stopage #########################


@router.post("/prise_per_stopage/", response_model=schemas.AddPricePerStopageOut)
def create_price(data: schemas.AddPricePerStopageCreate, db: Session = Depends(get_db)):
    return crud.create_price_per_stopage(db, data)

@router.get("/prise_per_stopage/{id}", response_model=schemas.AddPricePerStopageOut)
def read_price(id: int, db: Session = Depends(get_db)):
    price = crud.get_price_per_stopage(db, id)
    if not price:
        raise HTTPException(status_code=404, detail="Price entry not found")
    return price

@router.get("/prise_per_stopage/", response_model=list[schemas.AddPricePerStopageOut])
def read_all_prices(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return crud.get_all_price_per_stopages(db, skip, limit)

@router.put("/prise_per_stopage/{id}", response_model=schemas.AddPricePerStopageOut)
def update_price(id: int, data: schemas.AddPricePerStopageUpdate, db: Session = Depends(get_db)):
    updated = crud.update_price_per_stopage(db, id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Price entry not found")
    return updated

@router.delete("/prise_per_stopage/{id}", response_model=schemas.AddPricePerStopageOut)
def delete_price(id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_price_per_stopage(db, id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Price entry not found")
    return deleted