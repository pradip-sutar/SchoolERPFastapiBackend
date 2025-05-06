from fastapi import HTTPException
from sqlalchemy.orm import Session
from . import schemas, repository,models
from . models import *

########################### vehicle ###########################

class VehicleService:

    def __init__(self, db: Session):
        self.repo = repository.VehicleRepository(db)

    def get_all_vehicles(self):
        return self.repo.get_all()

    def get_vehicle_by_id(self, vehicle_id: int):
        vehicle = self.repo.get_by_id(vehicle_id)
        if not vehicle:
            raise HTTPException(status_code=404, detail="Vehicle not found")
        return vehicle

    def create_vehicle(self, vehicle: schemas.VehicleCreate):
        return self.repo.create(vehicle)

    def update_vehicle(self, vehicle_id: int, vehicle_data: schemas.VehicleUpdate):
        db_vehicle = self.get_vehicle_by_id(vehicle_id)
        return self.repo.update(db_vehicle, vehicle_data)

    def delete_vehicle(self, vehicle_id: int):
        db_vehicle = self.get_vehicle_by_id(vehicle_id)
        self.repo.delete(db_vehicle)
        return {"message": "Vehicle deleted successfully"}
    
################################# course ###########################

class CourseService:

    def __init__(self, db: Session):
        self.repo = repository.CourseRepository(db)

    def get_all_courses(self):
        return self.repo.get_all()

    def get_course_by_id(self, course_id: int):
        course = self.repo.get_by_id(course_id)
        if not course:
            raise HTTPException(status_code=404, detail="Course not found")
        return course

    def create_course(self, course: schemas.CourseCreate):
        return self.repo.create(course)

    def update_course(self, course_id: int, course_data: schemas.CourseUpdate):
        db_course = self.get_course_by_id(course_id)
        return self.repo.update(db_course, course_data)

    def delete_course(self, course_id: int):
        db_course = self.get_course_by_id(course_id)
        self.repo.delete(db_course)
        return {"message": "Course deleted successfully"}
    
############################# stream ###########################
    
class StreamService:
    def __init__(self, db: Session):
        self.repo = repository.StreamRepository(db)

    def get_all_streams(self):
        return self.repo.get_all()

    def get_stream_by_id(self, stream_id: int):
        stream = self.repo.get_by_id(stream_id)
        if not stream:
            raise HTTPException(status_code=404, detail="Stream not found")
        return stream

    def create_stream(self, stream: schemas.StreamCreate):
        return self.repo.create(stream)

    def update_stream(self, stream_id: int, stream_data: schemas.StreamUpdate):
        db_stream = self.get_stream_by_id(stream_id)
        return self.repo.update(db_stream, stream_data)

    def delete_stream(self, stream_id: int):
        db_stream = self.get_stream_by_id(stream_id)
        self.repo.delete(db_stream)
        return {"message": "Stream deleted successfully"}
    
############################# class ###########################
    
class ClassService:
    def __init__(self, db: Session):
        self.repo = repository.ClassRepository(db)

    def get_all_classes(self):
        return self.repo.get_all()

    def get_class_by_id(self, class_id: int):
        db_class = self.repo.get_by_id(class_id)
        if not db_class:
            raise HTTPException(status_code=404, detail="Class not found")
        return db_class

    def create_class(self, class_data: schemas.ClassCreate):
        return self.repo.create(class_data)

    def update_class(self, class_id: int, class_data: schemas.ClassUpdate):
        db_class = self.get_class_by_id(class_id)
        return self.repo.update(db_class, class_data)

    def delete_class(self, class_id: int):
        db_class = self.get_class_by_id(class_id)
        self.repo.delete(db_class)
        return {"message": "Class deleted successfully"}
    
############################## section ###########################

class SectionService:
    def __init__(self, db: Session):
        self.repo = repository.SectionRepository(db)
        self.db = db

    def get_all_sections(self):
        return self.repo.get_all()

    def get_section_by_id(self, section_id: int):
        section = self.repo.get_by_id(section_id)
        if not section:
            raise HTTPException(status_code=404, detail="Section not found")
        return section

    def create_section(self, section_data: schemas.SectionCreate):
        if not self.db.query(ClassTable).filter(ClassTable.id == section_data.class_id).first():
            raise HTTPException(status_code=400, detail="Invalid class_id")
        return self.repo.create(section_data)

    def update_section(self, section_id: int, section_data: schemas.SectionUpdate):
        section = self.get_section_by_id(section_id)
        return self.repo.update(section, section_data)

    def delete_section(self, section_id: int):
        section = self.get_section_by_id(section_id)
        self.repo.delete(section)
        return {"message": "Section deleted successfully"}
    
############################## subject ###########################

class InstituteProfileService:
    def __init__(self, db: Session):
        self.repo = repository.InstituteProfileRepository(db)

    def get_all_profiles(self):
        return self.repo.get_all()

    def get_profile_by_id(self, profile_id: int):
        profile = self.repo.get_by_id(profile_id)
        if not profile:
            raise HTTPException(status_code=404, detail="Institute profile not found")
        return profile

    def create_profile(self, profile: schemas.InstituteProfileCreate):
        return self.repo.create(profile)

    def update_profile(self, profile_id: int, profile: schemas.InstituteProfileUpdate):
        updated = self.repo.update(profile_id, profile)
        if not updated:
            raise HTTPException(status_code=404, detail="Institute profile not found")
        return updated

    def delete_profile(self, profile_id: int):
        success = self.repo.delete(profile_id)
        if not success:
            raise HTTPException(status_code=404, detail="Institute profile not found")

######################### infrastructure ###########################
        
class InfrastructureService:
    def __init__(self, db: Session):
        self.repo = repository.InfrastructureRepository(db)

    def get_all_infrastructures(self):
        return self.repo.get_all()

    def get_infrastructure_by_id(self, infrastructure_id: int):
        infrastructure = self.repo.get_by_id(infrastructure_id)
        if not infrastructure:
            raise HTTPException(status_code=404, detail="Infrastructure not found")
        return infrastructure

    def create_infrastructure(self, infrastructure: schemas.InfrastructureCreate):
        return self.repo.create(infrastructure)

    def update_infrastructure(self, infrastructure_id: int, infrastructure: schemas.InfrastructureUpdate):
        updated = self.repo.update(infrastructure_id, infrastructure)
        if not updated:
            raise HTTPException(status_code=404, detail="Infrastructure not found")
        return updated

    def delete_infrastructure(self, infrastructure_id: int):
        success = self.repo.delete(infrastructure_id)
        if not success:
            raise HTTPException(status_code=404, detail="Infrastructure not found")

########################## club details ###########################

class ClubDetailsService:
    def __init__(self, db: Session):
        self.repo = repository.ClubDetailsRepository(db)

    def get_all_clubs(self):
        return self.repo.get_all()

    def get_club_by_id(self, club_id: int):
        club = self.repo.get_by_id(club_id)
        if not club:
            raise HTTPException(status_code=404, detail="Club not found")
        return club

    def create_club(self, club: schemas.ClubDetailsCreate):
        return self.repo.create(club)

    def update_club(self, club_id: int, club: schemas.ClubDetailsUpdate):
        updated_club = self.repo.update(club_id, club)
        if not updated_club:
            raise HTTPException(status_code=404, detail="Club not found")
        return updated_club

    def delete_club(self, club_id: int):
        success = self.repo.delete(club_id)
        if not success:
            raise HTTPException(status_code=404, detail="Club not found")

########################### holiday ###########################

class HolidayService:
    def __init__(self, db: Session):
        self.db = db
        self.repository = repository.HolidayRepository(db)

    def get_holiday(self, holiday_id: int):
        """Fetch a holiday by its ID"""
        return self.repository.get_holiday(holiday_id)

    def get_all_holidays(self, skip: int = 0, limit: int = 10):
        """Fetch a list of holidays"""
        return self.repository.get_all_holidays(skip, limit)

    def create_holiday(self, holiday: schemas.HolidayCreate):
        """Create a new holiday"""
        return self.repository.create_holiday(holiday)

    def update_holiday(self, holiday_id: int, holiday: schemas.HolidayUpdate):
        """Update an existing holiday"""
        return self.repository.update_holiday(holiday_id, holiday)

    def delete_holiday(self, holiday_id: int):
        """Delete a holiday by its ID"""
        return self.repository.delete_holiday(holiday_id)

############################ event ###########################

class EventService:
    def __init__(self, db: Session):
        self.db = db
        self.repository = repository.EventRepository(db)

    def get_all_events(self):
        return self.repository.get_all()

    def get_event(self, event_id: int):
        event = self.repository.get_by_id(event_id)
        if not event:
            raise HTTPException(status_code=404, detail="Event not found")
        return event

    def create_event(self, event_data: schemas.EventCreate):
        return self.repository.create(event_data)

    def update_event(self, event_id: int, event_data: schemas.EventUpdate):
        updated_event = self.repository.update(event_id, event_data)
        if not updated_event:
            raise HTTPException(status_code=404, detail="Event not found")
        return updated_event

    def delete_event(self, event_id: int):
        deleted_event = self.repository.delete(event_id)
        if not deleted_event:
            raise HTTPException(status_code=404, detail="Event not found")
        return deleted_event

############################# exam ###########################

class ExamService:
    def __init__(self, db: Session):
        self.repository = repository.ExamRepository(db)

    def get_all_exams(self):
        return self.repository.get_all()

    def get_exam_by_id(self, exam_id: int):
        exam = self.repository.get_by_id(exam_id)
        if not exam:
            raise HTTPException(status_code=404, detail="Exam not found")
        return exam

    def create_exam(self, exam_data: schemas.ExamCreate):
        return self.repository.create(exam_data)

    def update_exam(self, exam_id: int, exam_data: schemas.ExamUpdate):
        updated_exam = self.repository.update(exam_id, exam_data)
        if not updated_exam:
            raise HTTPException(status_code=404, detail="Exam not found")
        return updated_exam

    def delete_exam(self, exam_id: int):
        deleted = self.repository.delete(exam_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Exam not found")
        return deleted

############################## academic year ###########################

class AcademicYearService:
    def __init__(self, db: Session):
        self.repo = repository.AcademicYearRepository(db)

    def get_all_academic_years(self):
        return self.repo.get_all()

    def get_academic_year_by_id(self, academic_year_id: int):
        year = self.repo.get_by_id(academic_year_id)
        if not year:
            raise HTTPException(status_code=404, detail="Academic year not found")
        return year

    def create_academic_year(self, data: schemas.AcademicYearCreate):
        return self.repo.create(data)

    def update_academic_year(self, academic_year_id: int, data: schemas.AcademicYearUpdate):
        updated = self.repo.update(academic_year_id, data)
        if not updated:
            raise HTTPException(status_code=404, detail="Academic year not found")
        return updated

    def delete_academic_year(self, academic_year_id: int):
        deleted = self.repo.delete(academic_year_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Academic year not found")
        return deleted

############################### department ###########################

class DepartmentService:
    def __init__(self, db: Session):
        self.repo = repository.DepartmentRepository(db)

    def get_departments(self):
        return self.repo.get_all()

    def get_department(self, department_id: int):
        department = self.repo.get_by_id(department_id)
        if not department:
            raise HTTPException(status_code=404, detail="Department not found")
        return department

    def create_department(self, data: schemas.DepartmentCreate):
        return self.repo.create(data)

    def update_department(self, department_id: int, data: schemas.DepartmentUpdate):
        updated = self.repo.update(department_id, data)
        if not updated:
            raise HTTPException(status_code=404, detail="Department not found")
        return updated

    def delete_department(self, department_id: int):
        deleted = self.repo.delete(department_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Department not found")
        return deleted
    
############################### designation ###########################    

class DesignationService:
    def __init__(self, db: Session):
        self.repo = repository.DesignationRepository(db)

    def get_designations(self):
        return self.repo.get_all()

    def get_designation(self, designation_id: int):
        designation = self.repo.get_by_id(designation_id)
        if not designation:
            raise HTTPException(status_code=404, detail="Designation not found")
        return designation

    def create_designation(self, data: schemas.DesignationCreate):
        return self.repo.create(data)

    def update_designation(self, designation_id: int, data: schemas.DesignationUpdate):
        updated = self.repo.update(designation_id, data)
        if not updated:
            raise HTTPException(status_code=404, detail="Designation not found")
        return updated

    def delete_designation(self, designation_id: int):
        deleted = self.repo.delete(designation_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Designation not found")
        return deleted
    
############################# syllabus ###########################

class SyllabusService:
    def __init__(self, db: Session):
        self.repo = repository.SyllabusRepository(db)

    def get_syllabuses(self):
        return self.repo.get_all()

    def get_syllabus(self, syllabus_id: int):
        syllabus = self.repo.get_by_id(syllabus_id)
        if not syllabus:
            raise HTTPException(status_code=404, detail="Syllabus not found")
        return syllabus

    def create_syllabus(self, data: schemas.SyllabusCreate):
        return self.repo.create(data)

    def update_syllabus(self, syllabus_id: int, data: schemas.SyllabusUpdate):
        updated = self.repo.update(syllabus_id, data)
        if not updated:
            raise HTTPException(status_code=404, detail="Syllabus not found")
        return updated

    def delete_syllabus(self, syllabus_id: int):
        deleted = self.repo.delete(syllabus_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Syllabus not found")
        return deleted