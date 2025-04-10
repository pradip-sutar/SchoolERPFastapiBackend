from fastapi import FastAPI
from db.database import Base, engine
from services.master_service.routes import include_routers


app = FastAPI(title="School ERP  2.0 FA")

# Create tables
Base.metadata.create_all(bind=engine)

app.include_router(include_routers)
# app.include_router(master_router, prefix="/api/v1")