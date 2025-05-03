from sqlalchemy.orm import Session
from . import schemas
from . import repository, schemas

################################### Student Attendance ###############################

class StudentAttendanceService:
    def __init__(self, db: Session):
        self.repo = repository.StudentAttendanceRepository(db)

    def get_all_attendance(self):
        return self.repo.get_all()

    def get_attendance(self, attendance_id: int):
        return self.repo.get_by_id(attendance_id)

    def create_attendance(self, attendance_data: schemas.StudentAttendanceCreate):
        return self.repo.create(attendance_data)

    def update_attendance(self, attendance_id: int, update_data: schemas.StudentAttendanceUpdate):
        return self.repo.update(attendance_id, update_data)

    def delete_attendance(self, attendance_id: int):
        return self.repo.delete(attendance_id)

################################### Student Leave ###############################

class StudentLeaveRequestService:
    def __init__(self, db: Session):
        self.repo = repository.StudentLeaveRequestRepository(db)

    def list_leave_requests(self):
        return self.repo.get_all()

    def get_leave_request(self, leave_id: int):
        return self.repo.get_by_id(leave_id)

    def create_leave_request(self, data: schemas.StudentLeaveRequestCreate):
        return self.repo.create(data)

    def update_leave_request(self, leave_id: int, data: schemas.StudentLeaveRequestUpdate):
        return self.repo.update(leave_id, data)

    def delete_leave_request(self, leave_id: int):
        return self.repo.delete(leave_id)
    
############################# staff attendance ###############################

class StaffAttendanceService:
    def __init__(self, db: Session):
        self.repo = repository.StaffAttendanceRepository(db)

    def list_attendance(self):
        return self.repo.get_all()

    def get_attendance(self, attendance_id: int):
        return self.repo.get_by_id(attendance_id)

    def create_attendance(self, data: schemas.StaffAttendanceCreate):
        return self.repo.create(data)

    def update_attendance(self, attendance_id: int, data: schemas.StaffAttendanceUpdate):
        return self.repo.update(attendance_id, data)

    def delete_attendance(self, attendance_id: int):
        return self.repo.delete(attendance_id)
    
############################### staff leave ###############################

class StaffLeaveService:
    def __init__(self, db: Session):
        self.repo = repository.StaffLeaveRepository(db)

    def list_requests(self):
        return self.repo.get_all()

    def get_request(self, request_id: int):
        return self.repo.get_by_id(request_id)

    def create_request(self, data: schemas.StaffLeaveRequestCreate):
        return self.repo.create(data)

    def update_request(self, request_id: int, data: schemas.StaffLeaveRequestUpdate):
        return self.repo.update(request_id, data)

    def delete_request(self, request_id: int):
        return self.repo.delete(request_id)