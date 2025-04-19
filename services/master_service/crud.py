from sqlalchemy.orm import Session
from services.master_service import models , schemas
from services.master_service.models import *
from services.master_service.schemas import *
from fastapi import HTTPException
from sqlalchemy.orm import joinedload
from fastapi import HTTPException, status

##################### vehicle #########################

def create_vehicle(db: Session, vehicle: schemas.VehicleCreate):
    db_vehicle = models.Vehicle(**vehicle.dict())
    db.add(db_vehicle)
    db.commit()
    db.refresh(db_vehicle)
    return db_vehicle

def get_vehicles(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.Vehicle).offset(skip).limit(limit).all()

def get_vehicle(db: Session, vehicle_id: int):
    return db.query(models.Vehicle).filter(models.Vehicle.id == vehicle_id).first()

def update_vehicle(db: Session, vehicle_id: int, data: schemas.VehicleCreate):
    vehicle = get_vehicle(db, vehicle_id)
    if vehicle:
        for key, value in data.dict().items():
            setattr(vehicle, key, value)
        db.commit()
        db.refresh(vehicle)
    return vehicle

def delete_vehicle(db: Session, vehicle_id: int):
    vehicle = get_vehicle(db, vehicle_id)
    if vehicle:
        db.delete(vehicle)
        db.commit()
    return vehicle

##################### Courses #########################

def create_course(db: Session, course: schemas.CourseCreate):
    db_course = models.Course(**course.dict())
    db.add(db_course)
    db.commit()
    db.refresh(db_course)
    return db_course

def get_course(db: Session, course_id: int):
    return db.query(models.Course).filter(models.Course.id == course_id).first()

def get_all_courses(db: Session):
    return db.query(models.Course).all()

def update_course(db: Session, course_id: int, course_data: schemas.CourseUpdate):
    db_course = get_course(db, course_id)
    if db_course:
        for key, value in course_data.dict().items():
            setattr(db_course, key, value)
        db.commit()
        db.refresh(db_course)
    return db_course

def delete_course(db: Session, course_id: int):
    db_course = get_course(db, course_id)
    if db_course:
        db.delete(db_course)
        db.commit()
    return db_course

########################### stream #########################

def create_stream(db: Session, stream: schemas.StreamCreate):
    course = get_course(db, stream.course_id)
    if not course:
        raise HTTPException(status_code=400, detail="Course not found")

    db_stream = models.Stream(**stream.dict())
    db.add(db_stream)
    db.commit()
    db.refresh(db_stream)
    return db_stream

def get_all_streams(db: Session):
    return db.query(models.Stream).all()

def get_stream(db: Session, stream_id: int):
    return db.query(models.Stream).filter(models.Stream.id == stream_id).first()

def update_stream(db: Session, stream_id: int, stream: schemas.StreamUpdate):
    db_stream = get_stream(db, stream_id)
    if not db_stream:
        raise HTTPException(status_code=404, detail="Stream not found")

    for key, value in stream.dict(exclude_unset=True).items():
        setattr(db_stream, key, value)

    db.commit()
    db.refresh(db_stream)
    return db_stream

def delete_stream(db: Session, stream_id: int):
    db_stream = get_stream(db, stream_id)
    if not db_stream:
        raise HTTPException(status_code=404, detail="Stream not found")

    db.delete(db_stream)
    db.commit()
    return {"msg": "Stream deleted"}

####################### class #########################

def create_class(db: Session, class_data: schemas.ClassCreate): 
    # Check if stream exists
    stream = db.query(models.Stream).filter(models.Stream.id == class_data.stream_id).first()
    if not stream:
        raise HTTPException(status_code=404, detail="Stream not found")

    new_class = models.ClassTable(**class_data.dict())
    db.add(new_class)
    db.commit()
    db.refresh(new_class)
    return new_class

def get_all_classes(db: Session):
    return db.query(models.ClassTable).all()

def get_class_by_id(db: Session, class_id: int):
    class_obj = db.query(models.ClassTable).filter(models.ClassTable.id == class_id).first()
    if not class_obj:
        raise HTTPException(status_code=404, detail="Class not found")
    return class_obj

def update_class(db: Session, class_id: int, class_data: schemas.ClassUpdate):
    class_obj = db.query(models.ClassTable).filter(models.ClassTable.id == class_id).first()
    if not class_obj:
        raise HTTPException(status_code=404, detail="Class not found")
    for key, value in class_data.dict(exclude_unset=True).items():
        setattr(class_obj, key, value)
    db.commit()
    db.refresh(class_obj)
    return class_obj

def delete_class(db: Session, class_id: int):
    class_obj = db.query(models.ClassTable).filter(models.ClassTable.id == class_id).first()
    if not class_obj:
        raise HTTPException(status_code=404, detail="Class not found")
    db.delete(class_obj)
    db.commit()
    return {"detail": "Class deleted"}
####################### Section #########################

def create_section(db: Session, section: schemas.SectionCreate):
    class_instance = db.query(models.ClassTable).filter(models.ClassTable.id == section.class_id).first()
    if not class_instance:
        raise HTTPException(status_code=404, detail="Class not found")
    
    db_section = models.Section(**section.dict())
    db.add(db_section)
    db.commit()
    db.refresh(db_section)
    return db_section


def get_all_sections(db: Session):
    return db.query(models.Section).all()


def get_section_by_id(db: Session, section_id: int):
    section = db.query(models.Section).filter(models.Section.id == section_id).first()
    if not section:
        raise HTTPException(status_code=404, detail="Section not found")
    return section


def update_section(db: Session, section_id: int, section: schemas.SectionUpdate):
    db_section = db.query(models.Section).filter(models.Section.id == section_id).first()
    if not db_section:
        raise HTTPException(status_code=404, detail="Section not found")

    for key, value in section.dict(exclude_unset=True).items():
        setattr(db_section, key, value)

    db.commit()
    db.refresh(db_section)
    return db_section


def delete_section(db: Session, section_id: int):
    db_section = db.query(models.Section).filter(models.Section.id == section_id).first()
    if not db_section:
        raise HTTPException(status_code=404, detail="Section not found")

    db.delete(db_section)
    db.commit()
    return {"message": "Section deleted successfully"}

######################### Institute Profile Management #########################

def create_institute_profile(db: Session, data: InstituteProfileCreate):
    institute_profile = InstituteProfile(**data.dict())
    db.add(institute_profile)
    db.commit()
    db.refresh(institute_profile)
    return institute_profile

def get_all_institute_profiles(db: Session):
    return db.query(InstituteProfile).all()

def get_institute_profile_by_id(db: Session, id: int):
    return db.query(InstituteProfile).filter(InstituteProfile.id == id).first()

def update_institute_profile(db: Session, id: int, data: InstituteProfileUpdate):
    institute_profile = db.query(InstituteProfile).filter(InstituteProfile.id == id).first()
    if institute_profile:
        for key, value in data.dict(exclude_unset=True).items():
            setattr(institute_profile, key, value)
        db.commit()
        db.refresh(institute_profile)
    return institute_profile

def delete_institute_profile(db: Session, id: int):
    institute_profile = db.query(InstituteProfile).filter(InstituteProfile.id == id).first()
    if institute_profile:
        db.delete(institute_profile)
        db.commit()
    return institute_profile

####################### Infrastructure Management #########################

def create_infrastructure(db: Session, infrastructure: schemas.InfrastructureCreate):
    db_infra = models.Infrastructure(**infrastructure.dict())
    db.add(db_infra)
    db.commit()
    db.refresh(db_infra)
    return db_infra

def get_infrastructure(db: Session, infra_id: int):
    return db.query(models.Infrastructure).filter(models.Infrastructure.id == infra_id).first()

def get_infrastructures(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.Infrastructure).offset(skip).limit(limit).all()

def update_infrastructure(db: Session, infra_id: int, infrastructure: schemas.InfrastructureUpdate):
    db_infra = db.query(models.Infrastructure).filter(models.Infrastructure.id == infra_id).first()
    if db_infra:
        for key, value in infrastructure.dict().items():
            setattr(db_infra, key, value)
        db.commit()
        db.refresh(db_infra)
    return db_infra

def delete_infrastructure(db: Session, infra_id: int):
    db_infra = db.query(models.Infrastructure).filter(models.Infrastructure.id == infra_id).first()
    if db_infra:
        db.delete(db_infra)
        db.commit()
    return db_infra

######################## Club Management #########################

def create_club_details(db: Session, club_details: schemas.ClubDetailsCreate):
    db_club = models.ClubDetails(**club_details.dict())
    db.add(db_club)
    db.commit()
    db.refresh(db_club)
    return db_club

def get_club_details(db: Session, club_id: int):
    return db.query(models.ClubDetails).filter(models.ClubDetails.id == club_id).first()

def get_all_club_details(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.ClubDetails).offset(skip).limit(limit).all()

def update_club_details(db: Session, club_id: int, club_details: schemas.ClubDetailsUpdate):
    db_club = db.query(models.ClubDetails).filter(models.ClubDetails.id == club_id).first()
    if db_club:
        for key, value in club_details.dict().items():
            setattr(db_club, key, value)
        db.commit()
        db.refresh(db_club)
    return db_club

def delete_club_details(db: Session, club_id: int):
    db_club = db.query(models.ClubDetails).filter(models.ClubDetails.id == club_id).first()
    if db_club:
        db.delete(db_club)
        db.commit()
    return db_club

#################### Holiday_Calende ##########################

def create_holiday(db: Session, holiday: schemas.HolidayCreate):
    db_holiday = models.HolidayCalendar(**holiday.dict())
    db.add(db_holiday)
    db.commit()
    db.refresh(db_holiday)
    return db_holiday

def get_holiday(db: Session, holiday_id: int):
    return db.query(models.HolidayCalendar).filter(models.HolidayCalendar.id == holiday_id).first()

def get_all_holidays(db: Session):
    return db.query(models.HolidayCalendar).all()

def update_holiday(db: Session, holiday_id: int, updated_data: schemas.HolidayUpdate):
    db_holiday = get_holiday(db, holiday_id)
    if db_holiday:
        for key, value in updated_data.dict().items():
            setattr(db_holiday, key, value)
        db.commit()
        db.refresh(db_holiday)
    return db_holiday

def delete_holiday(db: Session, holiday_id: int):
    db_holiday = get_holiday(db, holiday_id)
    if db_holiday:
        db.delete(db_holiday)
        db.commit()
    return db_holiday

#######################  events #######################

def create_event(db: Session, event: EventCreate):
    new_event = Event(**event.dict())
    db.add(new_event)
    db.commit()
    db.refresh(new_event)
    return new_event

def get_events(db: Session):
    return db.query(Event).all()

def get_event(db: Session, event_id: int):
    return db.query(Event).filter(Event.id == event_id).first()

def update_event(db: Session, event_id: int, updated_data: EventUpdate):
    event = db.query(Event).filter(Event.id == event_id).first()
    if event:
        for key, value in updated_data.dict(exclude_unset=True).items():
            setattr(event, key, value)
        db.commit()
        db.refresh(event)
    return event

def delete_event(db: Session, event_id: int):
    event = db.query(Event).filter(Event.id == event_id).first()
    if event:
        db.delete(event)
        db.commit()
    return event

######################  EXAM ###########################

def create_exam(db: Session, exam: ExamCreate):
    exam_data = exam.dict()
    new_exam = Exam(**exam_data)
    db.add(new_exam)
    db.commit()
    db.refresh(new_exam)
    return new_exam

def get_exams(db: Session):
    return db.query(Exam).all()

def get_exam(db: Session, exam_id: int):
    return db.query(Exam).filter(Exam.id == exam_id).first()


def update_exam(db: Session, exam_id: int, exam_data: ExamUpdate):
    exam = db.query(Exam).filter(Exam.id == exam_id).first()
    if exam:
        for key, value in exam_data.dict(exclude_unset=True).items():
            setattr(exam, key, value)
        db.commit()
        db.refresh(exam)
    return exam

def delete_exam(db: Session, exam_id: int):
    exam = db.query(Exam).filter(Exam.id == exam_id).first()
    if exam:
        db.delete(exam)
        db.commit()
    return exam

########################### Academic Year #########################


def create_academic_year(db: Session, year: schemas.AcademicYearCreate):
    db_year = models.AcademicYear(**year.dict())
    db.add(db_year)
    db.commit()
    db.refresh(db_year)
    return db_year

def get_all_academic_years(db: Session):
    return db.query(models.AcademicYear).all()

def get_academic_year(db: Session, year_id: int):
    return db.query(models.AcademicYear).filter(models.AcademicYear.id == year_id).first()

def update_academic_year(db: Session, year_id: int, updated: schemas.AcademicYearUpdate):
    db_year = get_academic_year(db, year_id)
    if db_year:
        for key, value in updated.dict().items():
            setattr(db_year, key, value)
        db.commit()
        db.refresh(db_year)
    return db_year

def delete_academic_year(db: Session, year_id: int):
    db_year = get_academic_year(db, year_id)
    if db_year:
        db.delete(db_year)
        db.commit()
    return db_year

############################ department #############################

def create_department(db: Session, data: DepartmentCreate):
    dept = Department(**data.dict())
    db.add(dept)
    db.commit()
    db.refresh(dept)
    return dept

def get_all_departments(db: Session):
    return db.query(Department).all()

def get_department_by_id(db: Session, id: int):
    return db.query(Department).filter(Department.id == id).first()

def update_department(db: Session, id: int, data: DepartmentUpdate):
    dept = db.query(Department).filter(Department.id == id).first()
    if dept:
        for key, value in data.dict(exclude_unset=True).items():
            setattr(dept, key, value)
        db.commit()
        db.refresh(dept)
    return dept

def delete_department(db: Session, id: int):
    dept = db.query(Department).filter(Department.id == id).first()
    if dept:
        db.delete(dept)
        db.commit()
    return dept

####################### designation #########################

def create_designation(db: Session, data: DesignationCreate):
    designation = Designation(**data.dict())
    db.add(designation)
    db.commit()
    db.refresh(designation)
    return designation

def get_all_designations(db: Session):
    return db.query(Designation).all()

def get_designation_by_id(db: Session, id: int):
    return db.query(Designation).filter(Designation.id == id).first()

def update_designation(db: Session, id: int, data: DesignationUpdate):
    designation = db.query(Designation).filter(Designation.id == id).first()
    if designation:
        for key, value in data.dict(exclude_unset=True).items():
            setattr(designation, key, value)
        db.commit()
        db.refresh(designation)
    return designation

def delete_designation(db: Session, id: int):
    designation = db.query(Designation).filter(Designation.id == id).first()
    if designation:
        db.delete(designation)
        db.commit()
    return designation

############################### sylabus #############################

def create_syllabus(db: Session, data: SyllabusCreate):
    syllabus = Syllabus(**data.dict())
    db.add(syllabus)
    db.commit()
    db.refresh(syllabus)
    return syllabus

def get_all_syllabi(db: Session):
    return db.query(Syllabus).all()

def get_syllabus_by_id(db: Session, id: int):
    return db.query(Syllabus).filter(Syllabus.id == id).first()

def update_syllabus(db: Session, id: int, data: SyllabusUpdate):
    syllabus = db.query(Syllabus).filter(Syllabus.id == id).first()
    if syllabus:
        for key, value in data.dict(exclude_unset=True).items():
            setattr(syllabus, key, value)
        db.commit()
        db.refresh(syllabus)
    return syllabus

def delete_syllabus(db: Session, id: int):
    syllabus = db.query(Syllabus).filter(Syllabus.id == id).first()
    if syllabus:
        db.delete(syllabus)
        db.commit()
    return syllabus