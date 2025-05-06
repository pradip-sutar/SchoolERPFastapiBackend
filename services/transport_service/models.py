from sqlalchemy import Column, Integer, String, ForeignKey, Float
from sqlalchemy.orm import relationship
from db.database import Base


#################### Add Route  #########################

class AddRoute(Base):
    __tablename__ = "add_routes"

    id = Column(Integer, primary_key=True, index=True)
    route_name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"))  # Assuming vehicle table name is `vehicles`
    vehicle = relationship("Vehicle")

####################### add_stop #########################

class AddStopage(Base):
    __tablename__ = "add_stopages"

    id = Column(Integer, primary_key=True, index=True)
    stopage_name = Column(String, nullable=False)
    landmark = Column(String, nullable=True)
    route_id = Column(Integer, ForeignKey("add_routes.id"))
    bus_id = Column(Integer, ForeignKey("add_routes.id"))

    route = relationship("AddRoute", foreign_keys=[route_id])
    bus = relationship("AddRoute", foreign_keys=[bus_id])
    
####################### prise per stopage ###########################

class AddPricePerStopage(Base):
    __tablename__ = "add_price_per_stopages"

    id = Column(Integer, primary_key=True, index=True)
    bus_id = Column(Integer, ForeignKey("vehicles.id"))  # from master_service
    stopage_id = Column(Integer, ForeignKey("add_stopages.id"))  # from transport_service
    price = Column(Float, nullable=False)

    bus = relationship("Vehicle", backref="stopage_prices")  # import Vehicle in this file from master_service
    stopage = relationship("AddStopage", backref="pricing")