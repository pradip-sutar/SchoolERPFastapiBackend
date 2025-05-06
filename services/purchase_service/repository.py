from sqlalchemy.orm import Session
from . import models, schemas

############################### Purchase Order ################################

class PurchaseOrderRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.PurchaseOrder).all()

    def get_by_id(self, order_id: int):
        return self.db.query(models.PurchaseOrder).filter(models.PurchaseOrder.id == order_id).first()

    def create(self, order_data: schemas.PurchaseOrderCreate):
        order = models.PurchaseOrder(**order_data.dict())
        self.db.add(order)
        self.db.commit()
        self.db.refresh(order)
        return order

    def update(self, order_id: int, order_data: schemas.PurchaseOrderUpdate):
        order = self.get_by_id(order_id)
        if not order:
            return None
        for field, value in order_data.dict().items():
            setattr(order, field, value)
        self.db.commit()
        self.db.refresh(order)
        return order

    def delete(self, order_id: int):
        order = self.get_by_id(order_id)
        if not order:
            return None
        self.db.delete(order)
        self.db.commit()
        return order

################################ Assets ################################

class AssetRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.Asset).all()

    def get_by_id(self, asset_id: int):
        return self.db.query(models.Asset).filter(models.Asset.id == asset_id).first()

    def create(self, asset_data: schemas.AssetCreate):
        asset = models.Asset(**asset_data.dict())
        self.db.add(asset)
        self.db.commit()
        self.db.refresh(asset)
        return asset

    def update(self, asset_id: int, asset_data: schemas.AssetUpdate):
        asset = self.get_by_id(asset_id)
        if not asset:
            return None
        for field, value in asset_data.dict().items():
            setattr(asset, field, value)
        self.db.commit()
        self.db.refresh(asset)
        return asset

    def delete(self, asset_id: int):
        asset = self.get_by_id(asset_id)
        if not asset:
            return None
        self.db.delete(asset)
        self.db.commit()
        return asset

