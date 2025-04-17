from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.database import SessionLocal
from . import schemas, crud
from typing import List
from db.database import *

router = APIRouter(tags=["Master"])

##################### vehicle #########################

@router.post("/vehicle/", response_model=schemas.VehicleOut)
def create_vehicle(vehicle: schemas.VehicleCreate, db: Session = Depends(get_db)):
    return crud.create_vehicle(db, vehicle)

@router.get("/vehicle/", response_model=List[schemas.VehicleOut])
def read_vehicles(db: Session = Depends(get_db)):
    return crud.get_vehicles(db)

@router.get("/vehicle/{vehicle_id}", response_model=schemas.VehicleOut)
def read_vehicle(vehicle_id: int, db: Session = Depends(get_db)):
    vehicle = crud.get_vehicle(db, vehicle_id)
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    return vehicle

@router.put("/vehicle/{vehicle_id}", response_model=schemas.VehicleOut)
def update_vehicle(vehicle_id: int, updated: schemas.VehicleCreate, db: Session = Depends(get_db)):
    vehicle = crud.update_vehicle(db, vehicle_id, updated)
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    return vehicle

@router.delete("/vehicle/{vehicle_id}")
def delete_vehicle(vehicle_id: int, db: Session = Depends(get_db)):
    vehicle = crud.delete_vehicle(db, vehicle_id)
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    return {"message": f"Vehicle {vehicle_id} deleted successfully."}

##################### Courses #########################

@router.post("/courses/", response_model=schemas.CourseOut)  # Course == CourseOut
def create_course(course: schemas.CourseCreate, db: Session = Depends(get_db)):
    return crud.create_course(db=db, course=course)

@router.get("/courses/{course_id}", response_model=schemas.CourseOut)
def read_course(course_id: int, db: Session = Depends(get_db)):
    db_course = crud.get_course(db, course_id=course_id)
    if db_course is None:
        raise HTTPException(status_code=404, detail="Course not found")
    return db_course

@router.get("/courses/", response_model=List[schemas.CourseOut])
def read_courses(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    courses = crud.get_courses(db, skip=skip, limit=limit)
    return courses

@router.put("/courses/{course_id}", response_model=schemas.CourseOut)
def update_course(course_id: int, course: schemas.CourseUpdate, db: Session = Depends(get_db)):
    db_course = crud.update_course(db, course_id=course_id, course=course)
    if db_course is None:
        raise HTTPException(status_code=404, detail="Course not found")
    return db_course

@router.delete("/courses/{course_id}", response_model=schemas.CourseOut)
def delete_course(course_id: int, db: Session = Depends(get_db)):
    db_course = crud.delete_course(db, course_id=course_id)
    if db_course is None:
        raise HTTPException(status_code=404, detail="Course not found")
    return db_course

########################### stream #########################

# ---------- Stream APIs ----------
@router.post("/stream/", response_model=schemas.StreamOut)
def create_stream(stream: schemas.StreamCreate, db: Session = Depends(get_db)):
    return crud.create_stream(db, stream)

@router.get("/stream/", response_model=list[schemas.StreamOut])
def list_streams(db: Session = Depends(get_db)):
    return crud.get_all_streams(db)

@router.get("/stream/{stream_id}", response_model=schemas.StreamOut)
def get_single_stream(stream_id: int, db: Session = Depends(get_db)):
    db_stream = crud.get_stream(db, stream_id)
    if not db_stream:
        raise HTTPException(status_code=404, detail="Stream not found")
    return db_stream

@router.put("/stream/{stream_id}", response_model=schemas.StreamOut)
def update_stream(stream_id: int, stream: schemas.StreamUpdate, db: Session = Depends(get_db)):
    return crud.update_stream(db, stream_id, stream)

@router.delete("/stream/{stream_id}")
def delete_stream(stream_id: int, db: Session = Depends(get_db)):
    return crud.delete_stream(db, stream_id)

######################### Institute Profile Management #########################


@router.post("/institute_profile/", response_model=schemas.InstituteProfileOut)
def create_institute_profile(data: schemas.InstituteProfileCreate, db: Session = Depends(get_db)):
    return crud.create_institute_profile(db, data)


@router.get("/institute_profile/", response_model=List[schemas.InstituteProfileOut])
def get_all_institute_profiles(db: Session = Depends(get_db)):
    return crud.get_all_institute_profiles(db)

@router.get("/institute_profile/{id}", response_model=schemas.InstituteProfileOut)
def get_institute_profile(id: int, db: Session = Depends(get_db)):
    institute_profile = crud.get_institute_profile_by_id(db, id)
    if not institute_profile:
        raise HTTPException(status_code=404, detail="Institute profile not found")
    return institute_profile

@router.put("/institute_profile/{id}", response_model=schemas.InstituteProfileOut)
def update_institute_profile(id: int, data: schemas.InstituteProfileUpdate, db: Session = Depends(get_db)):
    updated = crud.update_institute_profile(db, id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Institute profile not found")
    return updated

@router.delete("/institute_profile/{id}")
def delete_institute_profile(id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_institute_profile(db, id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Institute profile not found")
    return {"message": "Institute profile deleted successfully"}

####################### Infrastructure Management #########################

@router.post("/infrastructure/", response_model=schemas.Infrastructure)
def create_infrastructure(infrastructure: schemas.InfrastructureCreate, db: Session = Depends(get_db)):
    return crud.create_infrastructure(db=db, infrastructure=infrastructure)

@router.get("/infrastructure/{infra_id}", response_model=schemas.Infrastructure)
def read_infrastructure(infra_id: int, db: Session = Depends(get_db)):
    db_infra = crud.get_infrastructure(db=db, infra_id=infra_id)
    if db_infra is None:
        raise HTTPException(status_code=404, detail="Infrastructure not found")
    return db_infra

@router.get("/infrastructure/", response_model=List[schemas.Infrastructure])
def read_infrastructures(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return crud.get_infrastructures(db=db, skip=skip, limit=limit)

@router.put("/infrastructure/{infra_id}", response_model=schemas.Infrastructure)
def update_infrastructure(infra_id: int, infrastructure: schemas.InfrastructureUpdate, db: Session = Depends(get_db)):
    db_infra = crud.update_infrastructure(db=db, infra_id=infra_id, infrastructure=infrastructure)
    if db_infra is None:
        raise HTTPException(status_code=404, detail="Infrastructure not found")
    return db_infra

@router.delete("/infrastructure/{infra_id}", response_model=schemas.Infrastructure)
def delete_infrastructure(infra_id: int, db: Session = Depends(get_db)):
    db_infra = crud.delete_infrastructure(db=db, infra_id=infra_id)
    if db_infra is None:
        raise HTTPException(status_code=404, detail="Infrastructure not found")
    return db_infra

######################## Club Management #########################

@router.post("/club_details/", response_model=schemas.ClubDetails)
def create_club(club: schemas.ClubDetailsCreate, db: Session = Depends(get_db)):
    return crud.create_club_details(db=db, club_details=club)

@router.get("/club_details/{club_id}", response_model=schemas.ClubDetails)
def read_club(club_id: int, db: Session = Depends(get_db)):
    db_club = crud.get_club_details(db, club_id=club_id)
    if db_club is None:
        raise HTTPException(status_code=404, detail="Club not found")
    return db_club

@router.get("/club_details/", response_model=List[schemas.ClubDetails])
def read_clubs(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return crud.get_all_club_details(db, skip=skip, limit=limit)

@router.put("/club_details/{club_id}", response_model=schemas.ClubDetails)
def update_club(club_id: int, club: schemas.ClubDetailsUpdate, db: Session = Depends(get_db)):
    db_club = crud.update_club_details(db, club_id=club_id, club_details=club)
    if db_club is None:
        raise HTTPException(status_code=404, detail="Club not found")
    return db_club

@router.delete("/club_details/{club_id}", response_model=schemas.ClubDetails)
def delete_club(club_id: int, db: Session = Depends(get_db)):
    db_club = crud.delete_club_details(db, club_id=club_id)
    if db_club is None:
        raise HTTPException(status_code=404, detail="Club not found")
    return db_club

#################### Holiday & Calende ##########################

@router.post("/holidays/", response_model=schemas.HolidayCalendarInDBBase)
def create_holiday(holiday: schemas.HolidayCalendarCreate, db: Session = Depends(get_db)):
    return crud.create_holiday(db=db, holiday=holiday)

@router.get("/holidays/{holiday_id}", response_model=schemas.HolidayCalendarInDBBase)
def read_holiday(holiday_id: int, db: Session = Depends(get_db)):
    db_holiday = crud.get_holiday(db, holiday_id=holiday_id)
    if db_holiday is None:
        raise HTTPException(status_code=404, detail="Holiday not found")
    return db_holiday

@router.get("/holidays/", response_model=List[schemas.HolidayCalendarInDBBase])
def read_holidays(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return crud.get_all_holidays(db, skip=skip, limit=limit)

@router.put("/holidays/{holiday_id}", response_model=schemas.HolidayCalendarInDBBase)
def update_holiday(holiday_id: int, holiday: schemas.HolidayCalendarCreate, db: Session = Depends(get_db)):
    db_holiday = crud.update_holiday(db, holiday_id=holiday_id, holiday=holiday)
    if db_holiday is None:
        raise HTTPException(status_code=404, detail="Holiday not found")
    return db_holiday

@router.delete("/holidays/{holiday_id}", response_model=schemas.HolidayCalendarInDBBase)
def delete_holiday(holiday_id: int, db: Session = Depends(get_db)):
    db_holiday = crud.delete_holiday(db, holiday_id=holiday_id)
    if db_holiday is None:
        raise HTTPException(status_code=404, detail="Holiday not found")
    return db_holiday

###########################  events ###############################


@router.post("/events/", response_model=schemas.EventOut)
def create_event(event: schemas.EventCreate, db: Session = Depends(get_db)):
    return crud.create_event(db, event)

@router.get("/events/", response_model=List[schemas.EventOut])
def read_events(db: Session = Depends(get_db)):
    return crud.get_events(db)

@router.get("/events/{event_id}", response_model=schemas.EventOut)
def read_event(event_id: int, db: Session = Depends(get_db)):
    event = crud.get_event(db, event_id)
    if event is None:
        raise HTTPException(status_code=404, detail="Event not found")
    return event

@router.put("/events/{event_id}", response_model=schemas.EventOut)
def update_event(event_id: int, event: schemas.EventUpdate, db: Session = Depends(get_db)):
    updated = crud.update_event(db, event_id, event)
    if updated is None:
        raise HTTPException(status_code=404, detail="Event not found")
    return updated

@router.delete("/events/{event_id}")
def delete_event(event_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_event(db, event_id)
    if deleted is None:
        raise HTTPException(status_code=404, detail="Event not found")
    return {"message": "Event deleted successfully"}
#############################  EXAM ##############################

@router.post("/exam/", response_model=schemas.ExamOut)
def create_exam(exam: schemas.ExamCreate, db: Session = Depends(get_db)):
    return crud.create_exam(db, exam)

@router.get("/exam/", response_model=List[schemas.ExamOut])
def read_exams(db: Session = Depends(get_db)):
    return crud.get_exams(db)

@router.get("/exam/{exam_id}", response_model=schemas.ExamOut)
def read_exam(exam_id: int, db: Session = Depends(get_db)):
    exam = crud.get_exam(db, exam_id)
    if not exam:
        raise HTTPException(status_code=404, detail="Exam not found")
    return exam

@router.put("/exam/{exam_id}", response_model=schemas.ExamOut)
def update_exam(exam_id: int, exam: schemas.ExamUpdate, db: Session = Depends(get_db)):
    updated = crud.update_exam(db, exam_id, exam)
    if not updated:
        raise HTTPException(status_code=404, detail="Exam not found")
    return updated

@router.delete("/exam/{exam_id}")
def delete_exam(exam_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_exam(db, exam_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Exam not found")
    return {"message": "Exam deleted successfully"}

#################### Archive Academic Year #######################


@router.post("/archived/", response_model=schemas.ArchivedDataOut)
def create_archived_data(data: schemas.ArchivedDataCreate, db: Session = Depends(get_db)):
    return crud.create_archived_data(db, data)

@router.get("/archived/", response_model=List[schemas.ArchivedDataOut])
def get_all_archived(db: Session = Depends(get_db)):
    return crud.get_all_archived_data(db)

@router.get("/archived/{id}", response_model=schemas.ArchivedDataOut)
def get_archived_by_id(id: int, db: Session = Depends(get_db)):
    archived = crud.get_archived_data_by_id(db, id)
    if not archived:
        raise HTTPException(status_code=404, detail="Archived record not found")
    return archived

@router.put("/archived/{id}", response_model=schemas.ArchivedDataOut)
def update_archived(id: int, data: schemas.ArchivedDataUpdate, db: Session = Depends(get_db)):
    updated = crud.update_archived_data(db, id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Archived record not found")
    return updated

@router.delete("/archived/{id}")
def delete_archived(id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_archived_data(db, id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Archived record not found")
    return {"message": "Archived record deleted successfully"}

##########################  Academic Year ######################


@router.post("/academic_year/", response_model=schemas.AcademicYearOut)
def create_year(data: schemas.AcademicYearCreate, db: Session = Depends(get_db)):
    return crud.create_academic_year(db, data)

@router.get("/academic_year/", response_model=list[schemas.AcademicYearOut])
def list_years(db: Session = Depends(get_db)):
    return crud.get_all_academic_years(db)

@router.get("/academic_year/{id}", response_model=schemas.AcademicYearOut)
def get_year(id: int, db: Session = Depends(get_db)):
    year = crud.get_academic_year_by_id(db, id)
    if not year:
        raise HTTPException(status_code=404, detail="Academic year not found")
    return year

@router.put("/academic_year/{id}", response_model=schemas.AcademicYearOut)
def update_year(id: int, data: schemas.AcademicYearUpdate, db: Session = Depends(get_db)):
    updated = crud.update_academic_year(db, id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Academic year not found")
    return updated

@router.delete("/academic_year/{id}")
def delete_year(id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_academic_year(db, id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Academic year not found")
    return {"message": "Academic year deleted successfully"}

############################  Class ######################


@router.post("/class/", response_model=schemas.ClassOut)
def create_class(data: schemas.ClassCreate, db: Session = Depends(get_db)):
    return crud.create_class(db, data)

@router.get("/class/", response_model=List[schemas.ClassOut])
def get_all_classes(db: Session = Depends(get_db)):
    return crud.get_all_classes(db)

@router.get("/class/{id}", response_model=schemas.ClassOut)
def get_class(id: int, db: Session = Depends(get_db)):
    class_obj = crud.get_class_by_id(db, id)
    if not class_obj:
        raise HTTPException(status_code=404, detail="Class not found")
    return class_obj

@router.put("/class/{id}", response_model=schemas.ClassOut)
def update_class(id: int, data: schemas.ClassUpdate, db: Session = Depends(get_db)):
    updated = crud.update_class(db, id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Class not found")
    return updated

@router.delete("/class/{id}")
def delete_class(id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_class(db, id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Class not found")
    return {"message": "Class deleted successfully"}

######################## Section #########################


@router.post("/section/", response_model=schemas.SectionOut)
def create_section(data: schemas.SectionCreate, db: Session = Depends(get_db)):
    return crud.create_section(db, data)

@router.get("/section/", response_model=List[schemas.SectionOut])
def get_all_sections(db: Session = Depends(get_db)):
    return crud.get_all_sections(db)

@router.get("/section/{id}", response_model=schemas.SectionOut)
def get_section(id: int, db: Session = Depends(get_db)):
    section = crud.get_section_by_id(db, id)
    if not section:
        raise HTTPException(status_code=404, detail="Section not found")
    return section

@router.put("/section/{id}", response_model=schemas.SectionOut)
def update_section(id: int, data: schemas.SectionUpdate, db: Session = Depends(get_db)):
    updated = crud.update_section(db, id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Section not found")
    return updated

@router.delete("/section/{id}")
def delete_section(id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_section(db, id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Section not found")
    return {"message": "Section deleted successfully"}

####################  department #########################


@router.post("/department/", response_model=schemas.DepartmentOut)
def create_department(data: schemas.DepartmentCreate, db: Session = Depends(get_db)):
    return crud.create_department(db, data)

@router.get("/department/", response_model=List[schemas.DepartmentOut])
def get_all_departments(db: Session = Depends(get_db)):
    return crud.get_all_departments(db)

@router.get("/department/{id}", response_model=schemas.DepartmentOut)
def get_department(id: int, db: Session = Depends(get_db)):
    dept = crud.get_department_by_id(db, id)
    if not dept:
        raise HTTPException(status_code=404, detail="Department not found")
    return dept

@router.put("/department/{id}", response_model=schemas.DepartmentOut)
def update_department(id: int, data: schemas.DepartmentUpdate, db: Session = Depends(get_db)):
    updated = crud.update_department(db, id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Department not found")
    return updated

@router.delete("/department/{id}")
def delete_department(id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_department(db, id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Department not found")
    return {"message": "Department deleted successfully"}

######################## designation #########################


@router.post("/designation/", response_model=schemas.DesignationOut)
def create_designation(data: schemas.DesignationCreate, db: Session = Depends(get_db)):
    return crud.create_designation(db, data)

@router.get("/designation/", response_model=list[schemas.DesignationOut])
def get_all_designations(db: Session = Depends(get_db)):
    return crud.get_all_designations(db)

@router.get("/designation/{id}", response_model=schemas.DesignationOut)
def get_designation(id: int, db: Session = Depends(get_db)):
    designation = crud.get_designation_by_id(db, id)
    if not designation:
        raise HTTPException(status_code=404, detail="Designation not found")
    return designation

@router.put("/designation/{id}", response_model=schemas.DesignationOut)
def update_designation(id: int, data: schemas.DesignationUpdate, db: Session = Depends(get_db)):
    updated = crud.update_designation(db, id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Designation not found")
    return updated

@router.delete("/designation/{id}")
def delete_designation(id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_designation(db, id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Designation not found")
    return {"message": "Designation deleted successfully"}

###########################  syllabus #########################


@router.post("/syllabus/", response_model=schemas.SyllabusOut)
def create_syllabus(data: schemas.SyllabusCreate, db: Session = Depends(get_db)):
    return crud.create_syllabus(db, data)

@router.get("/syllabus/", response_model=List[schemas.SyllabusOut])
def get_all_syllabus(db: Session = Depends(get_db)):
    return crud.get_all_syllabi(db)

@router.get("/syllabus/{id}", response_model=schemas.SyllabusOut)
def get_syllabus(id: int, db: Session = Depends(get_db)):
    syllabus = crud.get_syllabus_by_id(db, id)
    if not syllabus:
        raise HTTPException(status_code=404, detail="Syllabus not found")
    return syllabus

@router.put("/syllabus/{id}", response_model=schemas.SyllabusOut)
def update_syllabus(id: int, data: schemas.SyllabusUpdate, db: Session = Depends(get_db)):
    updated = crud.update_syllabus(db, id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Syllabus not found")
    return updated

@router.delete("/syllabus/{id}")
def delete_syllabus(id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_syllabus(db, id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Syllabus not found")
    return {"message": "Syllabus deleted successfully"}