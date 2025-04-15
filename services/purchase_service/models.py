from sqlalchemy import Column, Integer, String, Float, Date, Enum, Text ,ForeignKey
from db.database import Base
import enum
from sqlalchemy.orm import relationship

############################### purchase_order ###############################

class PurchaseStatus(str, enum.Enum):
    pending = "Pending"
    approved = "Approved"
    rejected = "Rejected"
    completed = "Completed"

class PurchaseOrder(Base):
    __tablename__ = "purchase_orders"

    id = Column(Integer, primary_key=True, index=True)
    supplier = Column(String, nullable=False)
    order_date = Column(Date, nullable=False)
    status = Column(Enum(PurchaseStatus), default=PurchaseStatus.pending)
    total_amount = Column(Float, nullable=False)
    description = Column(Text, nullable=True)  # optional notes or purpose
    payment_terms = Column(String, nullable=True)

############################ assets ###############################


class Asset(Base):
    __tablename__ = "assets"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    category = Column(String, nullable=False)
    serial_no = Column(String, unique=True, nullable=False)
    purchase_id = Column(Integer, ForeignKey("purchase_orders.id"), nullable=False)
    location = Column(String, nullable=False)
    condition = Column(String, nullable=True)
    depreciation_value = Column(Float, nullable=True)
    last_maintenance_date = Column(Date, nullable=True)
    disposal_date = Column(Date, nullable=True)

    purchase = relationship("PurchaseOrder", backref="assets")