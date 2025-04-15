from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.database import get_db
from . import crud, schemas

router = APIRouter(tags=["Purchase"])

############################ Purchase Order ###########################

@router.post("/purchase_order/", response_model=schemas.PurchaseOrderOut)
def create_order(order: schemas.PurchaseOrderCreate, db: Session = Depends(get_db)):
    return crud.create_purchase_order(db, order)

@router.get("/purchase_order/", response_model=list[schemas.PurchaseOrderOut])
def read_orders(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_all_orders(db, skip, limit)

@router.get("/purchase_order/{order_id}", response_model=schemas.PurchaseOrderOut)
def read_order(order_id: int, db: Session = Depends(get_db)):
    order = crud.get_order_by_id(db, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@router.put("/purchase_order/{order_id}", response_model=schemas.PurchaseOrderOut)
def update_order(order_id: int, order_data: schemas.PurchaseOrderUpdate, db: Session = Depends(get_db)):
    order = crud.update_order(db, order_id, order_data)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@router.delete("/purchase_order/{order_id}")
def delete_order(order_id: int, db: Session = Depends(get_db)):
    order = crud.delete_order(db, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return {"message": "Order deleted successfully"}

############################# Assets ###########################


@router.post("/assets/", response_model=schemas.AssetOut)
def create_asset(asset: schemas.AssetCreate, db: Session = Depends(get_db)):
    return crud.create_asset(db, asset)

@router.get("/assets/", response_model=list[schemas.AssetOut])
def read_assets(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_assets(db, skip, limit)

@router.get("/assets/{asset_id}", response_model=schemas.AssetOut)
def read_asset(asset_id: int, db: Session = Depends(get_db)):
    asset = crud.get_asset_by_id(db, asset_id)
    if not asset:
        raise HTTPException(status_code=404, detail="Asset not found")
    return asset

@router.put("/assets/{asset_id}", response_model=schemas.AssetOut)
def update_asset(asset_id: int, asset_data: schemas.AssetUpdate, db: Session = Depends(get_db)):
    asset = crud.update_asset(db, asset_id, asset_data)
    if not asset:
        raise HTTPException(status_code=404, detail="Asset not found")
    return asset

@router.delete("/assets/{asset_id}")
def delete_asset(asset_id: int, db: Session = Depends(get_db)):
    asset = crud.delete_asset(db, asset_id)
    if not asset:
        raise HTTPException(status_code=404, detail="Asset not found")
    return {"message": "Asset deleted successfully"}