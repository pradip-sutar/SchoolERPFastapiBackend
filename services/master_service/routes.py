from fastapi import APIRouter, Depends, HTTPException,status
from sqlalchemy.orm import Session
from db.database import SessionLocal
from typing import List
from db.database import *
from . import schemas, service
from db.database import get_db

router = APIRouter(tags=["Master"])

##################### vehicle #########################

@router.get("/vehicle/", response_model=list[schemas.VehicleOut])
def list_vehicles(db: Session = Depends(get_db)):
    return service.VehicleService(db).get_all_vehicles()

@router.get("/vehicle/{vehicle_id}", response_model=schemas.VehicleOut)
def get_vehicle(vehicle_id: int, db: Session = Depends(get_db)):
    return service.VehicleService(db).get_vehicle_by_id(vehicle_id)

@router.post("/vehicle/", response_model=schemas.VehicleOut)
def create_vehicle(vehicle: schemas.VehicleCreate, db: Session = Depends(get_db)):
    return service.VehicleService(db).create_vehicle(vehicle)

@router.put("/vehicle/{vehicle_id}", response_model=schemas.VehicleOut)
def update_vehicle(vehicle_id: int, vehicle: schemas.VehicleUpdate, db: Session = Depends(get_db)):
    return service.VehicleService(db).update_vehicle(vehicle_id, vehicle)

@router.delete("/vehicle/{vehicle_id}")
def delete_vehicle(vehicle_id: int, db: Session = Depends(get_db)):
    return service.VehicleService(db).delete_vehicle(vehicle_id)

##################### Courses #########################

@router.get("/courses/", response_model=list[schemas.CourseOut])
def list_courses(db: Session = Depends(get_db)):
    return service.CourseService(db).get_all_courses()

@router.get("/courses/{course_id}", response_model=schemas.CourseOut)
def get_course(course_id: int, db: Session = Depends(get_db)):
    return service.CourseService(db).get_course_by_id(course_id)

@router.post("/courses/", response_model=schemas.CourseOut)
def create_course(course: schemas.CourseCreate, db: Session = Depends(get_db)):
    return service.CourseService(db).create_course(course)

@router.put("/courses/{course_id}", response_model=schemas.CourseOut)
def update_course(course_id: int, course: schemas.CourseUpdate, db: Session = Depends(get_db)):
    return service.CourseService(db).update_course(course_id, course)

@router.delete("/courses/{course_id}")
def delete_course(course_id: int, db: Session = Depends(get_db)):
    return service.CourseService(db).delete_course(course_id)

########################### stream #########################

@router.get("/stream/", response_model=list[schemas.StreamOut])
def list_streams(db: Session = Depends(get_db)):
    return service.StreamService(db).get_all_streams()

@router.get("/stream/{stream_id}", response_model=schemas.StreamOut)
def get_stream(stream_id: int, db: Session = Depends(get_db)):
    return service.StreamService(db).get_stream_by_id(stream_id)

@router.post("/stream/", response_model=schemas.StreamOut)
def create_stream(stream: schemas.StreamCreate, db: Session = Depends(get_db)):
    return service.StreamService(db).create_stream(stream)

@router.put("/stream/{stream_id}", response_model=schemas.StreamOut)
def update_stream(stream_id: int, stream: schemas.StreamUpdate, db: Session = Depends(get_db)):
    return service.StreamService(db).update_stream(stream_id, stream)

@router.delete("/stream/{stream_id}")
def delete_stream(stream_id: int, db: Session = Depends(get_db)):
    return service.StreamService(db).delete_stream(stream_id)


############################  Class ######################

@router.get("/classes/", response_model=list[schemas.ClassOut])
def list_classes(db: Session = Depends(get_db)):
    return service.ClassService(db).get_all_classes()

@router.get("/classes/{class_id}", response_model=schemas.ClassOut)
def get_class(class_id: int, db: Session = Depends(get_db)):
    return service.ClassService(db).get_class_by_id(class_id)

@router.post("/classes/", response_model=schemas.ClassOut)
def create_class(class_data: schemas.ClassCreate, db: Session = Depends(get_db)):
    return service.ClassService(db).create_class(class_data)

@router.put("/classes/{class_id}", response_model=schemas.ClassOut)
def update_class(class_id: int, class_data: schemas.ClassUpdate, db: Session = Depends(get_db)):
    return service.ClassService(db).update_class(class_id, class_data)

@router.delete("/classes/{class_id}")
def delete_class(class_id: int, db: Session = Depends(get_db)):
    return service.ClassService(db).delete_class(class_id)

######################## Section #########################

def get_section_service(db: Session = Depends(get_db)) -> service.SectionService:
    return service.SectionService(db)

@router.get("/section/", response_model=list[schemas.SectionOut])
def get_all_sections(service: service.SectionService = Depends(get_section_service)):
    return service.get_all_sections()

@router.get("/section/{section_id}", response_model=schemas.SectionOut)
def get_section(section_id: int, service: service.SectionService = Depends(get_section_service)):
    return service.get_section_by_id(section_id)

@router.post("/section/", response_model=schemas.SectionOut, status_code=status.HTTP_201_CREATED)
def create_section(section: schemas.SectionCreate, service: service.SectionService = Depends(get_section_service)):
    return service.create_section(section)

@router.put("/section/{section_id}", response_model=schemas.SectionOut)
def update_section(section_id: int, section: schemas.SectionUpdate, service: service.SectionService = Depends(get_section_service)):
    return service.update_section(section_id, section)

@router.delete("/section/{section_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_section(section_id: int, service: service.SectionService = Depends(get_section_service)):
    service.delete_section(section_id)

######################### Institute Profile Management #########################

def get_profile_service(db: Session = Depends(get_db)) -> service.InstituteProfileService:
    return service.InstituteProfileService(db)

@router.get("/institute_profile/", response_model=list[schemas.InstituteProfileOut])
def get_all_profiles(service: service.InstituteProfileService = Depends(get_profile_service)):
    return service.get_all_profiles()

@router.get("/institute_profile/{profile_id}", response_model=schemas.InstituteProfileOut)
def get_profile(profile_id: int, service: service.InstituteProfileService = Depends(get_profile_service)):
    return service.get_profile_by_id(profile_id)

@router.post("/institute_profile/", response_model=schemas.InstituteProfileOut, status_code=status.HTTP_201_CREATED)
def create_profile(profile: schemas.InstituteProfileCreate, service: service.InstituteProfileService = Depends(get_profile_service)):
    return service.create_profile(profile)

@router.put("/institute_profile/{profile_id}", response_model=schemas.InstituteProfileOut)
def update_profile(profile_id: int, profile: schemas.InstituteProfileUpdate, service: service.InstituteProfileService = Depends(get_profile_service)):
    return service.update_profile(profile_id, profile)

@router.delete("/institute_profile/{profile_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_profile(profile_id: int, service: service.InstituteProfileService = Depends(get_profile_service)):
    service.delete_profile(profile_id)

####################### Infrastructure Management #########################

def get_infrastructure_service(db: Session = Depends(get_db)) -> service.InfrastructureService:
    return service.InfrastructureService(db)

@router.get("/infrastructure/", response_model=List[schemas.Infrastructure])
def get_all_infrastructures(service: service.InfrastructureService = Depends(get_infrastructure_service)):
    return service.get_all_infrastructures()

@router.get("/infrastructure/{infrastructure_id}", response_model=schemas.Infrastructure)
def get_infrastructure(infrastructure_id: int, service: service.InfrastructureService = Depends(get_infrastructure_service)):
    return service.get_infrastructure_by_id(infrastructure_id)

@router.post("/infrastructure/", response_model=schemas.Infrastructure, status_code=status.HTTP_201_CREATED)
def create_infrastructure(infrastructure: schemas.InfrastructureCreate, service: service.InfrastructureService = Depends(get_infrastructure_service)):
    return service.create_infrastructure(infrastructure)

@router.put("/infrastructure/{infrastructure_id}", response_model=schemas.Infrastructure)
def update_infrastructure(infrastructure_id: int, infrastructure: schemas.InfrastructureUpdate, service: service.InfrastructureService = Depends(get_infrastructure_service)):
    return service.update_infrastructure(infrastructure_id, infrastructure)

@router.delete("/infrastructure/{infrastructure_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_infrastructure(infrastructure_id: int, service: service.InfrastructureService = Depends(get_infrastructure_service)):
    service.delete_infrastructure(infrastructure_id)

######################## Club Management #########################

def get_club_service(db: Session = Depends(get_db)) -> service.ClubDetailsService:
    return service.ClubDetailsService(db)

@router.get("/club_details/", response_model=List[schemas.ClubDetails])
def get_all_clubs(service: service.ClubDetailsService = Depends(get_club_service)):
    return service.get_all_clubs()

@router.get("/club_details/{club_id}", response_model=schemas.ClubDetails)
def get_club(club_id: int, service: service.ClubDetailsService = Depends(get_club_service)):
    return service.get_club_by_id(club_id)

@router.post("/club_details/", response_model=schemas.ClubDetails, status_code=status.HTTP_201_CREATED)
def create_club(club: schemas.ClubDetailsCreate, service: service.ClubDetailsService = Depends(get_club_service)):
    return service.create_club(club)

@router.put("/club_details/{club_id}", response_model=schemas.ClubDetails)
def update_club(club_id: int, club: schemas.ClubDetailsUpdate, service: service.ClubDetailsService = Depends(get_club_service)):
    return service.update_club(club_id, club)

@router.delete("/club_details/{club_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_club(club_id: int, service: service.ClubDetailsService = Depends(get_club_service)):
    service.delete_club(club_id)

#################### Holiday_Calende ##########################

# Dependency
def get_holiday_service(db: Session = Depends(get_db)) -> service.HolidayService:
    return service.HolidayService(db)

# Get all holidays
@router.get("/holiday_calendar/", response_model=List[schemas.HolidayOut])
def get_all_holidays(service: service.HolidayService = Depends(get_holiday_service)):
    return service.get_all_holidays()

# Get a single holiday by ID
@router.get("/holiday_calendar/{holiday_id}", response_model=schemas.HolidayOut)
def get_holiday(holiday_id: int, service: service.HolidayService = Depends(get_holiday_service)):
    holiday = service.get_holiday(holiday_id)
    if not holiday:
        raise HTTPException(status_code=404, detail="Holiday not found")
    return holiday

# Create a new holiday
@router.post("/holiday_calendar/", response_model=schemas.HolidayOut, status_code=status.HTTP_201_CREATED)
def create_holiday(holiday: schemas.HolidayCreate, service: service.HolidayService = Depends(get_holiday_service)):
    return service.create_holiday(holiday)

# Update an existing holiday
@router.put("/holiday_calendar/{holiday_id}", response_model=schemas.HolidayOut)
def update_holiday(holiday_id: int, holiday: schemas.HolidayUpdate, service: service.HolidayService = Depends(get_holiday_service)):
    updated_holiday = service.update_holiday(holiday_id, holiday)
    if not updated_holiday:
        raise HTTPException(status_code=404, detail="Holiday not found")
    return updated_holiday

# Delete a holiday
@router.delete("/holiday_calendar/{holiday_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_holiday(holiday_id: int, service: service.HolidayService = Depends(get_holiday_service)):
    holiday = service.delete_holiday(holiday_id)
    if not holiday:
        raise HTTPException(status_code=404, detail="Holiday not found")

###########################  events ###############################

# Dependency to get the Event service instance
def get_event_service(db: Session = Depends(get_db)) -> service.EventService:
    return service.EventService(db)

# Get all events
@router.get("/events/", response_model=List[schemas.EventOut])
def get_all_events(service: service.EventService = Depends(get_event_service)):
    return service.get_all_events()

# Get event by ID
@router.get("/events/{event_id}", response_model=schemas.EventOut)
def get_event(event_id: int, service: service.EventService = Depends(get_event_service)):
    return service.get_event(event_id)

# Create a new event
@router.post("/events/", response_model=schemas.EventOut, status_code=status.HTTP_201_CREATED)
def create_event(event: schemas.EventCreate, service: service.EventService = Depends(get_event_service)):
    return service.create_event(event)

# Update an existing event
@router.put("/events/{event_id}", response_model=schemas.EventOut)
def update_event(event_id: int, event: schemas.EventUpdate, service: service.EventService = Depends(get_event_service)):
    return service.update_event(event_id, event)

# Delete an event
@router.delete("/events/{event_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_event(event_id: int, service: service.EventService = Depends(get_event_service)):
    service.delete_event(event_id)

#############################  EXAM ##############################

def get_exam_service(db: Session = Depends(get_db)) -> service.ExamService:
    return service.ExamService(db)

@router.get("/exams/", response_model=List[schemas.ExamOut])
def get_all_exams(service: service.ExamService = Depends(get_exam_service)):
    return service.get_all_exams()

@router.get("/exams/{exam_id}", response_model=schemas.ExamOut)
def get_exam(exam_id: int, service: service.ExamService = Depends(get_exam_service)):
    return service.get_exam_by_id(exam_id)

@router.post("/exams/", response_model=schemas.ExamOut, status_code=status.HTTP_201_CREATED)
def create_exam(exam: schemas.ExamCreate, service: service.ExamService = Depends(get_exam_service)):
    return service.create_exam(exam)

@router.put("/exams/{exam_id}", response_model=schemas.ExamOut)
def update_exam(exam_id: int, exam: schemas.ExamUpdate, service: service.ExamService = Depends(get_exam_service)):
    return service.update_exam(exam_id, exam)

@router.delete("/exams/{exam_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_exam(exam_id: int, service: service.ExamService = Depends(get_exam_service)):
    service.delete_exam(exam_id)

########################### Academic Year #############################

def get_academic_year_service(db: Session = Depends(get_db)) -> service.AcademicYearService:
    return service.AcademicYearService(db)

@router.get("/academic_years/", response_model=List[schemas.AcademicYearOut])
def get_all(service: service.AcademicYearService = Depends(get_academic_year_service)):
    return service.get_all_academic_years()

@router.get("/academic_years/{academic_year_id}", response_model=schemas.AcademicYearOut)
def get_one(academic_year_id: int, service: service.AcademicYearService = Depends(get_academic_year_service)):
    return service.get_academic_year_by_id(academic_year_id)

@router.post("/academic_years/", response_model=schemas.AcademicYearOut, status_code=status.HTTP_201_CREATED)
def create(data: schemas.AcademicYearCreate, service: service.AcademicYearService = Depends(get_academic_year_service)):
    return service.create_academic_year(data)

@router.put("/academic_years/{academic_year_id}", response_model=schemas.AcademicYearOut)
def update(academic_year_id: int, data: schemas.AcademicYearUpdate, service: service.AcademicYearService = Depends(get_academic_year_service)):
    return service.update_academic_year(academic_year_id, data)

@router.delete("/academic_years/{academic_year_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(academic_year_id: int, service: service.AcademicYearService = Depends(get_academic_year_service)):
    service.delete_academic_year(academic_year_id)

####################  department #########################

def get_department_service(db: Session = Depends(get_db)) -> service.DepartmentService:
    return service.DepartmentService(db)

@router.get("/departments/", response_model=List[schemas.DepartmentOut])
def get_all(service: service.DepartmentService = Depends(get_department_service)):
    return service.get_departments()

@router.get("/departments/{department_id}", response_model=schemas.DepartmentOut)
def get_one(department_id: int, service: service.DepartmentService = Depends(get_department_service)):
    return service.get_department(department_id)

@router.post("/departments/", response_model=schemas.DepartmentOut, status_code=status.HTTP_201_CREATED)
def create(data: schemas.DepartmentCreate, service: service.DepartmentService = Depends(get_department_service)):
    return service.create_department(data)

@router.put("/departments/{department_id}", response_model=schemas.DepartmentOut)
def update(department_id: int, data: schemas.DepartmentUpdate, service: service.DepartmentService = Depends(get_department_service)):
    return service.update_department(department_id, data)

@router.delete("/departments/{department_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(department_id: int, service: service.DepartmentService = Depends(get_department_service)):
    service.delete_department(department_id)

######################## designation #########################

def get_designation_service(db: Session = Depends(get_db)) -> service.DesignationService:
    return service.DesignationService(db)

@router.get("/designations/", response_model=List[schemas.DesignationOut])
def get_all(service: service.DesignationService = Depends(get_designation_service)):
    return service.get_designations()

@router.get("/designations/{designation_id}", response_model=schemas.DesignationOut)
def get_one(designation_id: int, service: service.DesignationService = Depends(get_designation_service)):
    return service.get_designation(designation_id)

@router.post("/designations/", response_model=schemas.DesignationOut, status_code=status.HTTP_201_CREATED)
def create(data: schemas.DesignationCreate, service: service.DesignationService = Depends(get_designation_service)):
    return service.create_designation(data)

@router.put("/designations/{designation_id}", response_model=schemas.DesignationOut)
def update(designation_id: int, data: schemas.DesignationUpdate, service: service.DesignationService = Depends(get_designation_service)):
    return service.update_designation(designation_id, data)

@router.delete("/designations/{designation_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(designation_id: int, service: service.DesignationService = Depends(get_designation_service)):
    service.delete_designation(designation_id)

###########################  syllabus #########################

def get_syllabus_service(db: Session = Depends(get_db)) -> service.SyllabusService:
    return service.SyllabusService(db)

@router.get("/syllabus/", response_model=List[schemas.SyllabusOut])
def read_all(service: service.SyllabusService = Depends(get_syllabus_service)):
    return service.get_syllabuses()

@router.get("/syllabus/{syllabus_id}", response_model=schemas.SyllabusOut)
def read_one(syllabus_id: int, service: service.SyllabusService = Depends(get_syllabus_service)):
    return service.get_syllabus(syllabus_id)

@router.post("/syllabus/", response_model=schemas.SyllabusOut, status_code=status.HTTP_201_CREATED)
def create(data: schemas.SyllabusCreate, service: service.SyllabusService = Depends(get_syllabus_service)):
    return service.create_syllabus(data)

@router.put("/syllabus/{syllabus_id}", response_model=schemas.SyllabusOut)
def update(syllabus_id: int, data: schemas.SyllabusUpdate, service: service.SyllabusService = Depends(get_syllabus_service)):
    return service.update_syllabus(syllabus_id, data)

@router.delete("/syllabus/{syllabus_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(syllabus_id: int, service: service.SyllabusService = Depends(get_syllabus_service)):
    service.delete_syllabus(syllabus_id)