from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from db.database import get_db
from . import schemas
from .service import *
from .import service, schemas

router = APIRouter(tags=["Attendance_Leave"])

#################################### Student Attendance ###############################

def get_attendance_service(db: Session = Depends(get_db)):
    return service.StudentAttendanceService(db)

@router.get("/attendance-leave/", response_model=list[schemas.StudentAttendanceOut])
def list_attendance_records(service: service.StudentAttendanceService = Depends(get_attendance_service)):
    return service.get_all_attendance()

@router.get("/attendance-leave/{attendance_id}", response_model=schemas.StudentAttendanceOut)
def get_attendance(attendance_id: int, service: service.StudentAttendanceService = Depends(get_attendance_service)):
    result = service.get_attendance(attendance_id)
    if not result:
        raise HTTPException(status_code=404, detail="Attendance record not found")
    return result

@router.post("/attendance-leave/", response_model=schemas.StudentAttendanceOut, status_code=status.HTTP_201_CREATED)
def create_attendance(data: schemas.StudentAttendanceCreate, service: service.StudentAttendanceService = Depends(get_attendance_service)):
    return service.create_attendance(data)

@router.put("/attendance-leave/{attendance_id}", response_model=schemas.StudentAttendanceOut)
def update_attendance(attendance_id: int, data: schemas.StudentAttendanceUpdate, service: service.StudentAttendanceService = Depends(get_attendance_service)):
    result = service.update_attendance(attendance_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Attendance record not found")
    return result

@router.delete("/attendance-leave/{attendance_id}")
def delete_attendance(attendance_id: int, service: service.StudentAttendanceService = Depends(get_attendance_service)):
    result = service.delete_attendance(attendance_id)
    if not result:
        raise HTTPException(status_code=404, detail="Attendance record not found")
    return {"detail": "Attendance record deleted successfully"}

##################################### Student Leave ###############################

@router.get("/student-leave/", response_model=list[schemas.StudentLeaveRequestOut])
def list_leave_requests(db: Session = Depends(get_db)):
    return service.StudentLeaveRequestService(db).list_leave_requests()

@router.get("/student-leave/{leave_id}", response_model=schemas.StudentLeaveRequestOut)
def get_leave_request(leave_id: int, db: Session = Depends(get_db)):
    leave = service.StudentLeaveRequestService(db).get_leave_request(leave_id)
    if not leave:
        raise HTTPException(status_code=404, detail="Leave request not found")
    return leave

@router.post("/student-leave/", response_model=schemas.StudentLeaveRequestOut, status_code=status.HTTP_201_CREATED)
def create_leave_request(data: schemas.StudentLeaveRequestCreate, db: Session = Depends(get_db)):
    return service.StudentLeaveRequestService(db).create_leave_request(data)

@router.put("/student-leave/{leave_id}", response_model=schemas.StudentLeaveRequestOut)
def update_leave_request(leave_id: int, data: schemas.StudentLeaveRequestUpdate, db: Session = Depends(get_db)):
    updated = service.StudentLeaveRequestService(db).update_leave_request(leave_id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Leave request not found")
    return updated

@router.delete("/student-leave/{leave_id}")
def delete_leave_request(leave_id: int, db: Session = Depends(get_db)):
    deleted = service.StudentLeaveRequestService(db).delete_leave_request(leave_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Leave request not found")
    return {"detail": "Leave request deleted successfully"}

####################################### staff attendance ###############################

@router.get("/staff-attendance/", response_model=list[schemas.StaffAttendanceOut])
def list_attendance(db: Session = Depends(get_db)):
    return service.StaffAttendanceService(db).list_attendance()

@router.get("/staff-attendance/{attendance_id}", response_model=schemas.StaffAttendanceOut)
def get_attendance(attendance_id: int, db: Session = Depends(get_db)):
    result = service.StaffAttendanceService(db).get_attendance(attendance_id)
    if not result:
        raise HTTPException(status_code=404, detail="Attendance record not found")
    return result

@router.post("/staff-attendance/", response_model=schemas.StaffAttendanceOut, status_code=status.HTTP_201_CREATED)
def create_attendance(data: schemas.StaffAttendanceCreate, db: Session = Depends(get_db)):
    return service.StaffAttendanceService(db).create_attendance(data)

@router.put("/staff-attendance/{attendance_id}", response_model=schemas.StaffAttendanceOut)
def update_attendance(attendance_id: int, data: schemas.StaffAttendanceUpdate, db: Session = Depends(get_db)):
    result = service.StaffAttendanceService(db).update_attendance(attendance_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Attendance record not found")
    return result

@router.delete("/staff-attendance/{attendance_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_attendance(attendance_id: int, db: Session = Depends(get_db)):
    result = service.StaffAttendanceService(db).delete_attendance(attendance_id)
    if not result:
        raise HTTPException(status_code=404, detail="Attendance record not found")
    return

######################################## staff leave ###############################

@router.get("/staff-leave/", response_model=list[schemas.StaffLeaveRequestOut])
def list_requests(db: Session = Depends(get_db)):
    return service.StaffLeaveService(db).list_requests()

@router.get("/staff-leave/{request_id}", response_model=schemas.StaffLeaveRequestOut)
def get_request(request_id: int, db: Session = Depends(get_db)):
    result = service.StaffLeaveService(db).get_request(request_id)
    if not result:
        raise HTTPException(status_code=404, detail="Leave request not found")
    return result

@router.post("/staff-leave/", response_model=schemas.StaffLeaveRequestOut, status_code=status.HTTP_201_CREATED)
def create_request(data: schemas.StaffLeaveRequestCreate, db: Session = Depends(get_db)):
    return service.StaffLeaveService(db).create_request(data)

@router.put("/staff-leave/{request_id}", response_model=schemas.StaffLeaveRequestOut)
def update_request(request_id: int, data: schemas.StaffLeaveRequestUpdate, db: Session = Depends(get_db)):
    result = service.StaffLeaveService(db).update_request(request_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Leave request not found")
    return result

@router.delete("/staff-leave/{request_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_request(request_id: int, db: Session = Depends(get_db)):
    result = service.StaffLeaveService(db).delete_request(request_id)
    if not result:
        raise HTTPException(status_code=404, detail="Leave request not found")
    return