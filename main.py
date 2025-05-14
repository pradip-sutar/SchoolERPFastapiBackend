from fastapi import FastAPI
from db.database import Base, engine
from services.master_service import models as master_models
from services.institute_service import models as institute_models
from services.institute_service.routes import router as institute_router
from services.master_service.routes import router as master_router
from services.transport_service.routes import router as transport_router
from services.purchase_service.routes import router as purchase_router
from services.student_service.routes import router as students_router
from services.teacher_service.routes import router as teacher_router
from services.timetable_service.routes import router as timetable_router
from services.syllabus_assignment_service.routes import router as syllabus_router
from services.event_service.routes import router as event_router
from services.exam_service.routes import router as exam_router
from services.attendance_leave_service.routes import router as attendance_router
from services.certificate_service.routes import router as certificate_router
from services.report_service.routes import router as report_router
from services.fee_service.routes import router as fee_router
from services.auth_service.routes import router as auth_router
import multiprocessing
import uvicorn
from services.auth_service import models as auth_models 
from websocket.ws_routes import router as websocket_router
from db.database import init_db
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse


app = FastAPI(title="School ERP FastAPI Backend")
init_db()
# Base.metadata.create_all(bind=engine)


# CORS for frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Include routers
app.include_router(master_router, prefix="/api/v1/master", tags=["Master"])
app.include_router(institute_router, prefix="/api/v2/institute", tags=["Institute"])
app.include_router(transport_router, prefix="/api/v2/transport", tags=["Transport"])
app.include_router(purchase_router, prefix="/api/v2/purchase", tags=["Purchase"])
app.include_router(students_router, prefix="/api/v2/students", tags=["Students"])
app.include_router(teacher_router, prefix="/api/v2/teacher", tags=["Teacher"])
app.include_router(timetable_router,prefix="/api/v2/time-table", tags=["Timetable"])
app.include_router(syllabus_router,prefix="/api/v2/syllabus", tags=["Syllabus_Assignment"])
app.include_router(event_router,prefix="/api/v2/event", tags=["Events"])
app.include_router(exam_router,prefix="/api/v2/exam", tags=["Exam"])
app.include_router(attendance_router,prefix="/api/v2/attendance", tags=["Attendance_Leave"])
app.include_router(certificate_router,prefix="/api/v2/certificate", tags=["Certificate"])
app.include_router(report_router,prefix="/api/v2/report", tags=["Attendance-Reports"])
app.include_router(fee_router,prefix="/api/v2/fee", tags=["Fee-Types"])
app.include_router(auth_router, prefix="/api/v2/auth", tags=["Authentication"])
app.include_router(websocket_router)

if __name__ == "__main__":
    multiprocessing.freeze_support()  # For Windows support
    uvicorn.run(app, host="0.0.0.0", port=8000)

# Optional route to serve HTML


@app.get("/")
async def homepage():
    with open("templates/index.html") as f:
        return HTMLResponse(content=f.read())