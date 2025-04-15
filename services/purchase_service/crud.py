from sqlalchemy.orm import Session
from . import models, schemas

########################### purchase_order ###########################

def create_purchase_order(db: Session, order: schemas.PurchaseOrderCreate):
    db_order = models.PurchaseOrder(**order.dict())
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order

def get_all_orders(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.PurchaseOrder).offset(skip).limit(limit).all()

def get_order_by_id(db: Session, order_id: int):
    return db.query(models.PurchaseOrder).filter(models.PurchaseOrder.id == order_id).first()

def update_order(db: Session, order_id: int, order_data: schemas.PurchaseOrderUpdate):
    order = get_order_by_id(db, order_id)
    if order:
        for key, value in order_data.dict(exclude_unset=True).items():
            setattr(order, key, value)
        db.commit()
        db.refresh(order)
    return order

def delete_order(db: Session, order_id: int):
    order = get_order_by_id(db, order_id)
    if order:
        db.delete(order)
        db.commit()
    return order

############################# assets ###############################


# Create
def create_asset(db: Session, asset: schemas.AssetCreate):
    db_asset = models.Asset(**asset.dict())
    db.add(db_asset)
    db.commit()
    db.refresh(db_asset)
    return db_asset

# Read All
def get_assets(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Asset).offset(skip).limit(limit).all()

# Read One
def get_asset_by_id(db: Session, asset_id: int):
    return db.query(models.Asset).filter(models.Asset.id == asset_id).first()

# Update
def update_asset(db: Session, asset_id: int, asset_data: schemas.AssetUpdate):
    asset = get_asset_by_id(db, asset_id)
    if asset:
        for key, value in asset_data.dict(exclude_unset=True).items():
            setattr(asset, key, value)
        db.commit()
        db.refresh(asset)
    return asset

# Delete
def delete_asset(db: Session, asset_id: int):
    asset = get_asset_by_id(db, asset_id)
    if asset:
        db.delete(asset)
        db.commit()
    return asset