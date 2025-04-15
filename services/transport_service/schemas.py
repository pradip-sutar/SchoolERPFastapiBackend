from pydantic import BaseModel
from typing import Optional

##################### add route #########################

class AddRouteBase(BaseModel):
    route_name: str
    description: Optional[str] = None
    vehicle_id: int

class AddRouteCreate(AddRouteBase):
    pass

class AddRouteUpdate(AddRouteBase):
    pass

class AddRouteOut(AddRouteBase):
    id: int

    class Config:
        from_attributes = True
######################## add_stop #########################


class AddStopageBase(BaseModel):
    stopage_name: str
    landmark: Optional[str] = None
    route_id: int
    bus_id: int

class AddStopageCreate(AddStopageBase):
    pass

class AddStopageUpdate(AddStopageBase):
    pass

class AddStopageOut(AddStopageBase):
    id: int

    class Config:
        from_attributes = True

######################## add_price_per_stopage #########################

class AddPricePerStopageBase(BaseModel):
    bus_id: int
    stopage_id: int
    price: float

class AddPricePerStopageCreate(AddPricePerStopageBase):
    pass

class AddPricePerStopageUpdate(AddPricePerStopageBase):
    pass

class AddPricePerStopageOut(AddPricePerStopageBase):
    id: int

    class Config:
        from_attributes = True