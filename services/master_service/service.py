from fastapi import FastAPI
from services.master_service.routes import router as vehicle_router

def include_routers(app: FastAPI):
    app.include_router(vehicle_router, prefix="/vehicles", tags=["Vehicles"])
