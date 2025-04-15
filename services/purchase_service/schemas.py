from pydantic import BaseModel
from typing import Optional
from datetime import date
from enum import Enum

# ############################### purchase_order ###############################

class PurchaseStatus(str, Enum):
    pending = "Pending"
    approved = "Approved"
    rejected = "Rejected"
    completed = "Completed"

class PurchaseOrderBase(BaseModel):
    supplier: str
    order_date: date
    status: Optional[PurchaseStatus] = PurchaseStatus.pending
    total_amount: float
    description: Optional[str] = None
    payment_terms: Optional[str] = None

class PurchaseOrderCreate(PurchaseOrderBase):
    pass

class PurchaseOrderUpdate(PurchaseOrderBase):
    pass

class PurchaseOrderOut(PurchaseOrderBase):
    id: int

    class Config:
        from_attributes = True

############################## assets ###############################


class AssetBase(BaseModel):
    name: str
    category: str
    serial_no: str
    purchase_id: int
    location: str
    condition: Optional[str] = None
    depreciation_value: Optional[float] = None
    last_maintenance_date: Optional[date] = None
    disposal_date: Optional[date] = None

class AssetCreate(AssetBase):
    pass

class AssetUpdate(AssetBase):
    pass

class AssetOut(AssetBase):
    id: int

    class Config:
        from_attributes = True