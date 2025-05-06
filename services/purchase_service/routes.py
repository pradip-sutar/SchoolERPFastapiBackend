from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from db.database import get_db
from . import schemas, service

router = APIRouter(tags=["Purchase"])

############################ Purchase Order ###########################

def get_service(db: Session = Depends(get_db)) -> service.PurchaseOrderService:
    return service.PurchaseOrderService(db)

@router.get("/purchase_order/", response_model=list[schemas.PurchaseOrderOut])
def list_orders(service: service.PurchaseOrderService = Depends(get_service)):
    return service.get_all()

@router.get("/purchase_order/{order_id}", response_model=schemas.PurchaseOrderOut)
def get_order(order_id: int, service: service.PurchaseOrderService = Depends(get_service)):
    return service.get_one(order_id)

@router.post("/purchase_order/", response_model=schemas.PurchaseOrderOut, status_code=status.HTTP_201_CREATED)
def create_order(order: schemas.PurchaseOrderCreate, service: service.PurchaseOrderService = Depends(get_service)):
    return service.create(order)

@router.put("/purchase_order/{order_id}", response_model=schemas.PurchaseOrderOut)
def update_order(order_id: int, order: schemas.PurchaseOrderUpdate, service: service.PurchaseOrderService = Depends(get_service)):
    return service.update(order_id, order)

@router.delete("/purchase_order/{order_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_order(order_id: int, service: service.PurchaseOrderService = Depends(get_service)):
    service.delete(order_id)

############################# Assets ###########################

def get_service(db: Session = Depends(get_db)) -> service.AssetService:
    return service.AssetService(db)

@router.get("/assets/", response_model=list[schemas.AssetOut])
def list_assets(service: service.AssetService = Depends(get_service)):
    return service.get_all()

@router.get("/assets/{asset_id}", response_model=schemas.AssetOut)
def get_asset(asset_id: int, service: service.AssetService = Depends(get_service)):
    return service.get_one(asset_id)

@router.post("/assets/", response_model=schemas.AssetOut, status_code=status.HTTP_201_CREATED)
def create_asset(asset: schemas.AssetCreate, service: service.AssetService = Depends(get_service)):
    return service.create(asset)

@router.put("/assets/{asset_id}", response_model=schemas.AssetOut)
def update_asset(asset_id: int, asset: schemas.AssetUpdate, service: service.AssetService = Depends(get_service)):
    return service.update(asset_id, asset)

@router.delete("/assets/{asset_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_asset(asset_id: int, service: service.AssetService = Depends(get_service)):
    service.delete(asset_id)