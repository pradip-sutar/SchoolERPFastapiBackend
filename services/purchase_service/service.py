from fastapi import HTTPException
from sqlalchemy.orm import Session
from .repository import *
from . import schemas

################################ Purchase Order ##############################

class PurchaseOrderService:
    def __init__(self, db: Session):
        self.repo = PurchaseOrderRepository(db)

    def get_all(self):
        return self.repo.get_all()

    def get_one(self, order_id: int):
        order = self.repo.get_by_id(order_id)
        if not order:
            raise HTTPException(status_code=404, detail="Purchase order not found")
        return order

    def create(self, order_data: schemas.PurchaseOrderCreate):
        return self.repo.create(order_data)

    def update(self, order_id: int, order_data: schemas.PurchaseOrderUpdate):
        updated = self.repo.update(order_id, order_data)
        if not updated:
            raise HTTPException(status_code=404, detail="Purchase order not found")
        return updated

    def delete(self, order_id: int):
        deleted = self.repo.delete(order_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Purchase order not found")
        return deleted

####################### assets ###############################

class AssetService:
    def __init__(self, db: Session):
        self.repo = AssetRepository(db)

    def get_all(self):
        return self.repo.get_all()

    def get_one(self, asset_id: int):
        asset = self.repo.get_by_id(asset_id)
        if not asset:
            raise HTTPException(status_code=404, detail="Asset not found")
        return asset

    def create(self, asset_data: schemas.AssetCreate):
        return self.repo.create(asset_data)

    def update(self, asset_id: int, asset_data: schemas.AssetUpdate):
        updated = self.repo.update(asset_id, asset_data)
        if not updated:
            raise HTTPException(status_code=404, detail="Asset not found")
        return updated

    def delete(self, asset_id: int):
        deleted = self.repo.delete(asset_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Asset not found")
        return deleted