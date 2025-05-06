from sqlalchemy.orm import Session,joinedload
from . import models, schemas

################## vehicle ##################

class VehicleRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.Vehicle).all()

    def get_by_id(self, vehicle_id: int):
        return self.db.query(models.Vehicle).filter(models.Vehicle.id == vehicle_id).first()

    def create(self, vehicle: schemas.VehicleCreate):
        db_vehicle = models.Vehicle(**vehicle.dict())
        self.db.add(db_vehicle)
        self.db.commit()
        self.db.refresh(db_vehicle)
        return db_vehicle

    def update(self, db_vehicle: models.Vehicle, vehicle_data: schemas.VehicleUpdate):
        for key, value in vehicle_data.dict().items():
            setattr(db_vehicle, key, value)
        self.db.commit()
        self.db.refresh(db_vehicle)
        return db_vehicle

    def delete(self, db_vehicle: models.Vehicle):
        self.db.delete(db_vehicle)
        self.db.commit()

###################### Courses #########################

class CourseRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.Course).all()

    def get_by_id(self, course_id: int):
        return self.db.query(models.Course).filter(models.Course.id == course_id).first()

    def create(self, course: schemas.CourseCreate):
        db_course = models.Course(**course.dict())
        self.db.add(db_course)
        self.db.commit()
        self.db.refresh(db_course)
        return db_course

    def update(self, db_course: models.Course, course_data: schemas.CourseUpdate):
        for key, value in course_data.dict().items():
            setattr(db_course, key, value)
        self.db.commit()
        self.db.refresh(db_course)
        return db_course

    def delete(self, db_course: models.Course):
        self.db.delete(db_course)
        self.db.commit()

########################### stream #########################
    
class StreamRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.Stream).all()

    def get_by_id(self, stream_id: int):
        return self.db.query(models.Stream).filter(models.Stream.id == stream_id).first()

    def create(self, stream: schemas.StreamCreate):
        db_stream = models.Stream(**stream.dict())
        self.db.add(db_stream)
        self.db.commit()
        self.db.refresh(db_stream)
        return db_stream

    def update(self, db_stream: models.Stream, stream_data: schemas.StreamUpdate):
        for key, value in stream_data.dict(exclude_unset=True).items():
            setattr(db_stream, key, value)
        self.db.commit()
        self.db.refresh(db_stream)
        return db_stream

    def delete(self, db_stream: models.Stream):
        self.db.delete(db_stream)
        self.db.commit()

############################ class #########################

class ClassRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.ClassTable).all()

    def get_by_id(self, class_id: int):
        return self.db.query(models.ClassTable).filter(models.ClassTable.id == class_id).first()

    def create(self, class_data: schemas.ClassCreate):
        db_class = models.ClassTable(**class_data.dict())
        self.db.add(db_class)
        self.db.commit()
        self.db.refresh(db_class)
        return db_class

    def update(self, db_class: models.ClassTable, class_data: schemas.ClassUpdate):
        for key, value in class_data.dict(exclude_unset=True).items():
            setattr(db_class, key, value)
        self.db.commit()
        self.db.refresh(db_class)
        return db_class

    def delete(self, db_class: models.ClassTable):
        self.db.delete(db_class)
        self.db.commit()

############################# section #########################

class SectionRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.Section).options(joinedload(models.Section.class_info)).all()

    def get_by_id(self, section_id: int):
        return self.db.query(models.Section).options(joinedload(models.Section.class_info)).filter(models.Section.id == section_id).first()

    def create(self, section_data: schemas.SectionCreate):
        db_section = models.Section(**section_data.dict())
        self.db.add(db_section)
        self.db.commit()
        self.db.refresh(db_section)
        return db_section

    def update(self, db_section: models.Section, section_data: schemas.SectionUpdate):
        for key, value in section_data.dict(exclude_unset=True).items():
            setattr(db_section, key, value)
        self.db.commit()
        self.db.refresh(db_section)
        return db_section

    def delete(self, db_section: models.Section):
        self.db.delete(db_section)
        self.db.commit()

############################## Institute Profile #########################

class InstituteProfileRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.InstituteProfile).all()

    def get_by_id(self, profile_id: int):
        return self.db.query(models.InstituteProfile).filter(models.InstituteProfile.id == profile_id).first()

    def create(self, profile: schemas.InstituteProfileCreate):
        new_profile = models.InstituteProfile(**profile.dict())
        self.db.add(new_profile)
        self.db.commit()
        self.db.refresh(new_profile)
        return new_profile

    def update(self, profile_id: int, profile: schemas.InstituteProfileUpdate):
        existing = self.get_by_id(profile_id)
        if not existing:
            return None
        for field, value in profile.dict(exclude_unset=True).items():
            setattr(existing, field, value)
        self.db.commit()
        self.db.refresh(existing)
        return existing

    def delete(self, profile_id: int):
        existing = self.get_by_id(profile_id)
        if not existing:
            return False
        self.db.delete(existing)
        self.db.commit()
        return True
    
############################# Infrastructure #########################
    
class InfrastructureRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.Infrastructure).all()

    def get_by_id(self, infrastructure_id: int):
        return self.db.query(models.Infrastructure).filter(models.Infrastructure.id == infrastructure_id).first()

    def create(self, infrastructure: schemas.InfrastructureCreate):
        new_infrastructure = models.Infrastructure(**infrastructure.dict())
        self.db.add(new_infrastructure)
        self.db.commit()
        self.db.refresh(new_infrastructure)
        return new_infrastructure

    def update(self, infrastructure_id: int, infrastructure: schemas.InfrastructureUpdate):
        existing = self.get_by_id(infrastructure_id)
        if not existing:
            return None
        for field, value in infrastructure.dict(exclude_unset=True).items():
            setattr(existing, field, value)
        self.db.commit()
        self.db.refresh(existing)
        return existing

    def delete(self, infrastructure_id: int):
        existing = self.get_by_id(infrastructure_id)
        if not existing:
            return False
        self.db.delete(existing)
        self.db.commit()
        return True

############################## Club Details #########################
    
class ClubDetailsRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.ClubDetails).all()

    def get_by_id(self, club_id: int):
        return self.db.query(models.ClubDetails).filter(models.ClubDetails.id == club_id).first()

    def create(self, club: schemas.ClubDetailsCreate):
        new_club = models.ClubDetails(**club.dict())
        self.db.add(new_club)
        self.db.commit()
        self.db.refresh(new_club)
        return new_club

    def update(self, club_id: int, club: schemas.ClubDetailsUpdate):
        existing_club = self.get_by_id(club_id)
        if not existing_club:
            return None
        for field, value in club.dict(exclude_unset=True).items():
            setattr(existing_club, field, value)
        self.db.commit()
        self.db.refresh(existing_club)
        return existing_club

    def delete(self, club_id: int):
        existing_club = self.get_by_id(club_id)
        if not existing_club:
            return False
        self.db.delete(existing_club)
        self.db.commit()
        return True
    
############################## Holiday Calendar #########################

class HolidayRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_holiday(self, holiday_id: int):
        """Fetch a holiday by its ID"""
        return self.db.query(models.HolidayCalendar).filter(models.HolidayCalendar.id == holiday_id).first()

    def get_all_holidays(self, skip: int = 0, limit: int = 10):
        """Fetch a list of holidays with pagination"""
        return self.db.query(models.HolidayCalendar).offset(skip).limit(limit).all()

    def create_holiday(self, holiday: schemas.HolidayCreate):
        """Create a new holiday"""
        db_holiday = models.HolidayCalendar(
            holiday_name=holiday.holiday_name,
            description=holiday.description,
            start_date=holiday.start_date,
            end_date=holiday.end_date,
            created_by=holiday.created_by
        )
        self.db.add(db_holiday)
        self.db.commit()
        self.db.refresh(db_holiday)
        return db_holiday

    def update_holiday(self, holiday_id: int, holiday: schemas.HolidayUpdate):
        """Update an existing holiday"""
        db_holiday = self.db.query(models.HolidayCalendar).filter(models.HolidayCalendar.id == holiday_id).first()
        if db_holiday:
            if holiday.holiday_name:
                db_holiday.holiday_name = holiday.holiday_name
            if holiday.description:
                db_holiday.description = holiday.description
            if holiday.start_date:
                db_holiday.start_date = holiday.start_date
            if holiday.end_date:
                db_holiday.end_date = holiday.end_date
            if holiday.created_by:
                db_holiday.created_by = holiday.created_by
            self.db.commit()
            self.db.refresh(db_holiday)
            return db_holiday
        return None

    def delete_holiday(self, holiday_id: int):
        """Delete a holiday by its ID"""
        db_holiday = self.db.query(models.HolidayCalendar).filter(models.HolidayCalendar.id == holiday_id).first()
        if db_holiday:
            self.db.delete(db_holiday)
            self.db.commit()
            return db_holiday
        return None

############################### Events #########################

class EventRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.Event).all()

    def get_by_id(self, event_id: int):
        return self.db.query(models.Event).filter(models.Event.id == event_id).first()

    def create(self, event_data: schemas.EventCreate):
        db_event = models.Event(**event_data.dict())
        self.db.add(db_event)
        self.db.commit()
        self.db.refresh(db_event)
        return db_event

    def update(self, event_id: int, event_data: schemas.EventUpdate):
        db_event = self.db.query(models.Event).filter(models.Event.id == event_id).first()
        if not db_event:
            return None

        for key, value in event_data.dict(exclude_unset=True).items():
            setattr(db_event, key, value)
        
        self.db.commit()
        self.db.refresh(db_event)
        return db_event

    def delete(self, event_id: int):
        db_event = self.db.query(models.Event).filter(models.Event.id == event_id).first()
        if not db_event:
            return None
        
        self.db.delete(db_event)
        self.db.commit()
        return db_event

############################### Exam #########################

class ExamRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.Exam).all()

    def get_by_id(self, exam_id: int):
        return self.db.query(models.Exam).filter(models.Exam.id == exam_id).first()

    def create(self, exam: schemas.ExamCreate):
        db_exam = models.Exam(**exam.dict())
        self.db.add(db_exam)
        self.db.commit()
        self.db.refresh(db_exam)
        return db_exam

    def update(self, exam_id: int, exam_data: schemas.ExamUpdate):
        db_exam = self.get_by_id(exam_id)
        if not db_exam:
            return None
        for field, value in exam_data.dict(exclude_unset=True).items():
            setattr(db_exam, field, value)
        self.db.commit()
        self.db.refresh(db_exam)
        return db_exam

    def delete(self, exam_id: int):
        db_exam = self.get_by_id(exam_id)
        if not db_exam:
            return None
        self.db.delete(db_exam)
        self.db.commit()
        return db_exam

############################### Academic Year #########################

class AcademicYearRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.AcademicYear).all()

    def get_by_id(self, academic_year_id: int):
        return self.db.query(models.AcademicYear).filter(models.AcademicYear.id == academic_year_id).first()

    def create(self, academic_year: schemas.AcademicYearCreate):
        db_year = models.AcademicYear(**academic_year.dict())
        self.db.add(db_year)
        self.db.commit()
        self.db.refresh(db_year)
        return db_year

    def update(self, academic_year_id: int, year_data: schemas.AcademicYearUpdate):
        db_year = self.get_by_id(academic_year_id)
        if not db_year:
            return None
        for key, value in year_data.dict(exclude_unset=True).items():
            setattr(db_year, key, value)
        self.db.commit()
        self.db.refresh(db_year)
        return db_year

    def delete(self, academic_year_id: int):
        db_year = self.get_by_id(academic_year_id)
        if not db_year:
            return None
        self.db.delete(db_year)
        self.db.commit()
        return db_year
    
############################### Department #########################

class DepartmentRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.Department).all()

    def get_by_id(self, department_id: int):
        return self.db.query(models.Department).filter(models.Department.id == department_id).first()

    def create(self, department: schemas.DepartmentCreate):
        db_department = models.Department(**department.dict())
        self.db.add(db_department)
        self.db.commit()
        self.db.refresh(db_department)
        return db_department

    def update(self, department_id: int, department_data: schemas.DepartmentUpdate):
        db_department = self.get_by_id(department_id)
        if not db_department:
            return None
        for key, value in department_data.dict(exclude_unset=True).items():
            setattr(db_department, key, value)
        self.db.commit()
        self.db.refresh(db_department)
        return db_department

    def delete(self, department_id: int):
        db_department = self.get_by_id(department_id)
        if not db_department:
            return None
        self.db.delete(db_department)
        self.db.commit()
        return db_department
    
############################### Designation #########################

class DesignationRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.Designation).all()

    def get_by_id(self, designation_id: int):
        return self.db.query(models.Designation).filter(models.Designation.id == designation_id).first()

    def create(self, designation: schemas.DesignationCreate):
        db_designation = models.Designation(**designation.dict())
        self.db.add(db_designation)
        self.db.commit()
        self.db.refresh(db_designation)
        return db_designation

    def update(self, designation_id: int, designation_data: schemas.DesignationUpdate):
        db_designation = self.get_by_id(designation_id)
        if not db_designation:
            return None
        for key, value in designation_data.dict(exclude_unset=True).items():
            setattr(db_designation, key, value)
        self.db.commit()
        self.db.refresh(db_designation)
        return db_designation

    def delete(self, designation_id: int):
        db_designation = self.get_by_id(designation_id)
        if not db_designation:
            return None
        self.db.delete(db_designation)
        self.db.commit()
        return db_designation
    
################################ Syllabus #########################

class SyllabusRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.Syllabus).all()

    def get_by_id(self, syllabus_id: int):
        return self.db.query(models.Syllabus).filter(models.Syllabus.id == syllabus_id).first()

    def create(self, syllabus: schemas.SyllabusCreate):
        db_syllabus = models.Syllabus(**syllabus.dict())
        self.db.add(db_syllabus)
        self.db.commit()
        self.db.refresh(db_syllabus)
        return db_syllabus

    def update(self, syllabus_id: int, syllabus_data: schemas.SyllabusUpdate):
        db_syllabus = self.get_by_id(syllabus_id)
        if not db_syllabus:
            return None
        for key, value in syllabus_data.dict(exclude_unset=True).items():
            setattr(db_syllabus, key, value)
        self.db.commit()
        self.db.refresh(db_syllabus)
        return db_syllabus

    def delete(self, syllabus_id: int):
        db_syllabus = self.get_by_id(syllabus_id)
        if not db_syllabus:
            return None
        self.db.delete(db_syllabus)
        self.db.commit()
        return db_syllabus