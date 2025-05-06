from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from . import schemas,service
from db.database import get_db  # adjust if different

#################### Add Route  #########################

router = APIRouter(tags=["Transport"])

def get_service(db: Session = Depends(get_db)) -> service.AddRouteService:
    return service.AddRouteService(db)

@router.get("/route/", response_model=list[schemas.AddRouteOut])
def list_routes(service: service.AddRouteService = Depends(get_service)):
    return service.get_all()

@router.get("/route/{route_id}", response_model=schemas.AddRouteOut)
def get_route(route_id: int, service: service.AddRouteService = Depends(get_service)):
    return service.get_one(route_id)

@router.post("/route/", response_model=schemas.AddRouteOut, status_code=status.HTTP_201_CREATED)
def create_route(route: schemas.AddRouteCreate, service: service.AddRouteService = Depends(get_service)):
    return service.create(route)

@router.put("/route/{route_id}", response_model=schemas.AddRouteOut)
def update_route(route_id: int, route: schemas.AddRouteUpdate, service: service.AddRouteService = Depends(get_service)):
    return service.update(route_id, route)

@router.delete("/route/{route_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_route(route_id: int, service: service.AddRouteService = Depends(get_service)):
    service.delete(route_id)

######################## add_stop #########################

def get_service(db: Session = Depends(get_db)) -> service.AddStopageService:
    return service.AddStopageService(db)

@router.get("/bus-stop/", response_model=list[schemas.AddStopageOut])
def list_stopages(service: service.AddStopageService = Depends(get_service)):
    return service.get_all()

@router.get("/bus-stop/{stopage_id}", response_model=schemas.AddStopageOut)
def get_stopage(stopage_id: int, service: service.AddStopageService = Depends(get_service)):
    return service.get_one(stopage_id)

@router.post("/bus-stop/", response_model=schemas.AddStopageOut, status_code=status.HTTP_201_CREATED)
def create_stopage(stopage: schemas.AddStopageCreate, service: service.AddStopageService = Depends(get_service)):
    return service.create(stopage)

@router.put("/bus-stop/{stopage_id}", response_model=schemas.AddStopageOut)
def update_stopage(stopage_id: int, stopage: schemas.AddStopageUpdate, service: service.AddStopageService = Depends(get_service)):
    return service.update(stopage_id, stopage)

@router.delete("/bus-stop/{stopage_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_stopage(stopage_id: int, service: service.AddStopageService = Depends(get_service)):
    service.delete(stopage_id)

########################## add_price_per_stopage #########################

def get_service(db: Session = Depends(get_db)) -> service.AddPricePerStopageService:
    return service.AddPricePerStopageService(db)

@router.get("/prise-per-stop/", response_model=list[schemas.AddPricePerStopageOut])
def list_all(service: service.AddPricePerStopageService = Depends(get_service)):
    return service.get_all()

@router.get("/prise-per-stop/{id}", response_model=schemas.AddPricePerStopageOut)
def get_one(id: int, service: service.AddPricePerStopageService = Depends(get_service)):
    return service.get_one(id)

@router.post("/prise-per-stop/", response_model=schemas.AddPricePerStopageOut, status_code=status.HTTP_201_CREATED)
def create(data: schemas.AddPricePerStopageCreate, service: service.AddPricePerStopageService = Depends(get_service)):
    return service.create(data)

@router.put("/prise-per-stop/{id}", response_model=schemas.AddPricePerStopageOut)
def update(id: int, data: schemas.AddPricePerStopageUpdate, service: service.AddPricePerStopageService = Depends(get_service)):
    return service.update(id, data)

@router.delete("/prise-per-stop/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(id: int, service: service.AddPricePerStopageService = Depends(get_service)):
    service.delete(id)