from sqlalchemy.orm import Session
from . import models, schemas

################################## Student Attendance ###############################

class StudentAttendanceRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.StudentAttendance).all()

    def get_by_id(self, attendance_id: int):
        return self.db.query(models.StudentAttendance).filter(models.StudentAttendance.id == attendance_id).first()

    def create(self, attendance_data: schemas.StudentAttendanceCreate):
        db_attendance = models.StudentAttendance(**attendance_data.dict())
        self.db.add(db_attendance)
        self.db.commit()
        self.db.refresh(db_attendance)
        return db_attendance

    def update(self, attendance_id: int, update_data: schemas.StudentAttendanceUpdate):
        db_attendance = self.get_by_id(attendance_id)
        if not db_attendance:
            return None
        for key, value in update_data.dict(exclude_unset=True).items():
            setattr(db_attendance, key, value)
        self.db.commit()
        self.db.refresh(db_attendance)
        return db_attendance

    def delete(self, attendance_id: int):
        db_attendance = self.get_by_id(attendance_id)
        if not db_attendance:
            return None
        self.db.delete(db_attendance)
        self.db.commit()
        return db_attendance

################################## Student Leave ###############################

class StudentLeaveRequestRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.StudentLeaveRequest).all()

    def get_by_id(self, leave_id: int):
        return self.db.query(models.StudentLeaveRequest).filter(models.StudentLeaveRequest.id == leave_id).first()

    def create(self, leave_data: schemas.StudentLeaveRequestCreate):
        leave = models.StudentLeaveRequest(**leave_data.dict())
        self.db.add(leave)
        self.db.commit()
        self.db.refresh(leave)
        return leave

    def update(self, leave_id: int, update_data: schemas.StudentLeaveRequestUpdate):
        leave = self.get_by_id(leave_id)
        if not leave:
            return None
        for key, value in update_data.dict(exclude_unset=True).items():
            setattr(leave, key, value)
        self.db.commit()
        self.db.refresh(leave)
        return leave

    def delete(self, leave_id: int):
        leave = self.get_by_id(leave_id)
        if not leave:
            return None
        self.db.delete(leave)
        self.db.commit()
        return leave
    
############################## staff attendance ###############################

class StaffAttendanceRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.StaffAttendance).all()

    def get_by_id(self, attendance_id: int):
        return self.db.query(models.StaffAttendance).filter(models.StaffAttendance.id == attendance_id).first()

    def create(self, attendance: schemas.StaffAttendanceCreate):
        db_attendance = models.StaffAttendance(**attendance.dict())
        self.db.add(db_attendance)
        self.db.commit()
        self.db.refresh(db_attendance)
        return db_attendance

    def update(self, attendance_id: int, update_data: schemas.StaffAttendanceUpdate):
        record = self.get_by_id(attendance_id)
        if not record:
            return None
        for key, value in update_data.dict(exclude_unset=True).items():
            setattr(record, key, value)
        self.db.commit()
        self.db.refresh(record)
        return record

    def delete(self, attendance_id: int):
        record = self.get_by_id(attendance_id)
        if not record:
            return None
        self.db.delete(record)
        self.db.commit()
        return record
    
################################# Staff Leave ###############################

class StaffLeaveRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.StaffLeaveRequest).all()

    def get_by_id(self, request_id: int):
        return self.db.query(models.StaffLeaveRequest).filter(models.StaffLeaveRequest.id == request_id).first()

    def create(self, leave_request: schemas.StaffLeaveRequestCreate):
        db_request = models.StaffLeaveRequest(**leave_request.dict())
        self.db.add(db_request)
        self.db.commit()
        self.db.refresh(db_request)
        return db_request

    def update(self, request_id: int, update_data: schemas.StaffLeaveRequestUpdate):
        db_request = self.get_by_id(request_id)
        if not db_request:
            return None
        for key, value in update_data.dict(exclude_unset=True).items():
            setattr(db_request, key, value)
        self.db.commit()
        self.db.refresh(db_request)
        return db_request

    def delete(self, request_id: int):
        db_request = self.get_by_id(request_id)
        if not db_request:
            return None
        self.db.delete(db_request)
        self.db.commit()
        return db_request