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

@router.post("/courses/", response_model=schemas.CourseOut)
def create(course: schemas.CourseCreate, db: Session = Depends(get_db)):
    return crud.create_course(db, course)

@router.get("/courses/", response_model=list[schemas.CourseOut])
def get_all(db: Session = Depends(get_db)):
    return crud.get_all_courses(db)

@router.get("/courses/{course_id}", response_model=schemas.CourseOut)
def get_one(course_id: int, db: Session = Depends(get_db)):
    course = crud.get_course(db, course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course

@router.put("/courses/{course_id}", response_model=schemas.CourseOut)
def update(course_id: int, course: schemas.CourseUpdate, db: Session = Depends(get_db)):
    updated = crud.update_course(db, course_id, course)
    if not updated:
        raise HTTPException(status_code=404, detail="Course not found")
    return updated

@router.delete("/courses/{course_id}")
def delete(course_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_course(db, course_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Course not found")
    return {"detail": "Course deleted successfully"}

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

############################  Class ######################

@router.post("/", response_model=schemas.ClassOut)
def create_class(class_data: schemas.ClassCreate, db: Session = Depends(get_db)):
    return crud.create_class(db, class_data)

@router.get("/", response_model=list[schemas.ClassOut])
def get_all_classes(db: Session = Depends(get_db)):
    return crud.get_all_classes(db)

@router.get("/{class_id}", response_model=schemas.ClassOut)
def get_class_by_id(class_id: int, db: Session = Depends(get_db)):
    return crud.get_class_by_id(db, class_id)

@router.put("/{class_id}", response_model=schemas.ClassOut)
def update_class(class_id: int, class_data: schemas.ClassUpdate, db: Session = Depends(get_db)):
    return crud.update_class(db, class_id, class_data)

@router.delete("/{class_id}")
def delete_class(class_id: int, db: Session = Depends(get_db)):
    return crud.delete_class(db, class_id)

######################## Section #########################

@router.post("/section/", response_model=schemas.SectionOut)
def create_section(section: schemas.SectionCreate, db: Session = Depends(get_db)):
    return crud.create_section(db, section)


@router.get("/section/", response_model=List[schemas.SectionOut])
def get_all_sections(db: Session = Depends(get_db)):
    return crud.get_all_sections(db)


@router.get("/section/{section_id}", response_model=schemas.SectionOut)
def get_section(section_id: int, db: Session = Depends(get_db)):
    return crud.get_section_by_id(db, section_id)


@router.put("/section/{section_id}", response_model=schemas.SectionOut)
def update_section(section_id: int, section: schemas.SectionUpdate, db: Session = Depends(get_db)):
    return crud.update_section(db, section_id, section)


@router.delete("/section/{section_id}")
def delete_section(section_id: int, db: Session = Depends(get_db)):
    return crud.delete_section(db, section_id)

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

#################### Holiday_Calende ##########################

@router.post("/holiday_calender/", response_model=schemas.HolidayOut)
def create(holiday: schemas.HolidayCreate, db: Session = Depends(get_db)):
    return crud.create_holiday(db, holiday)

@router.get("/holiday_calender/{holiday_id}", response_model=schemas.HolidayOut)
def read(holiday_id: int, db: Session = Depends(get_db)):
    holiday = crud.get_holiday(db, holiday_id)
    if not holiday:
        raise HTTPException(status_code=404, detail="Holiday not found")
    return holiday

@router.get("/holiday_calender/", response_model=list[schemas.HolidayOut])
def read_all(db: Session = Depends(get_db)):
    return crud.get_all_holidays(db)

@router.put("/holiday_calender/{holiday_id}", response_model=schemas.HolidayOut)
def update(holiday_id: int, holiday: schemas.HolidayUpdate, db: Session = Depends(get_db)):
    db_holiday = crud.update_holiday(db, holiday_id, holiday)
    if not db_holiday:
        raise HTTPException(status_code=404, detail="Holiday not found")
    return db_holiday

@router.delete("/holiday_calender/{holiday_id}")
def delete(holiday_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_holiday(db, holiday_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Holiday not found")
    return {"message": "Holiday deleted successfully"}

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

########################### Academic Year #############################

@router.post("/academic_year/", response_model=schemas.AcademicYearOut)
def create_academic_year(year: schemas.AcademicYearCreate, db: Session = Depends(get_db)):
    return crud.create_academic_year(db, year)

@router.get("/academic_year/", response_model=list[schemas.AcademicYearOut])
def get_all_years(db: Session = Depends(get_db)):
    return crud.get_all_academic_years(db)

@router.get("/academic_year/{year_id}", response_model=schemas.AcademicYearOut)
def get_year(year_id: int, db: Session = Depends(get_db)):
    year = crud.get_academic_year(db, year_id)
    if not year:
        raise HTTPException(status_code=404, detail="Academic year not found")
    return year

@router.put("/academic_year/{year_id}", response_model=schemas.AcademicYearOut)
def update_year(year_id: int, updated: schemas.AcademicYearUpdate, db: Session = Depends(get_db)):
    return crud.update_academic_year(db, year_id, updated)

@router.delete("/academic_year/{year_id}")
def delete_year(year_id: int, db: Session = Depends(get_db)):
    crud.delete_academic_year(db, year_id)
    return {"detail": "Deleted successfully"}

# #################### Archive Academic Year #######################

# @router.post("/archived/", response_model=schemas.ArchivedDataOut)
# def create_archived_data(data: schemas.ArchivedDataCreate, db: Session = Depends(get_db)):
#     return crud.create_archived_data(db, data)

# @router.get("/archived/", response_model=List[schemas.ArchivedDataOut])
# def get_all_archived(db: Session = Depends(get_db)):
#     return crud.get_all_archived_data(db)

# @router.get("/archived/{id}", response_model=schemas.ArchivedDataOut)
# def get_archived_by_id(id: int, db: Session = Depends(get_db)):
#     archived = crud.get_archived_data_by_id(db, id)
#     if not archived:
#         raise HTTPException(status_code=404, detail="Archived record not found")
#     return archived

# @router.put("/archived/{id}", response_model=schemas.ArchivedDataOut)
# def update_archived(id: int, data: schemas.ArchivedDataUpdate, db: Session = Depends(get_db)):
#     updated = crud.update_archived_data(db, id, data)
#     if not updated:
#         raise HTTPException(status_code=404, detail="Archived record not found")
#     return updated

# @router.delete("/archived/{id}")
# def delete_archived(id: int, db: Session = Depends(get_db)):
#     deleted = crud.delete_archived_data(db, id)
#     if not deleted:
#         raise HTTPException(status_code=404, detail="Archived record not found")
#     return {"message": "Archived record deleted successfully"}

# ##########################  Academic Year ######################

# @router.post("/academic_year/", response_model=schemas.AcademicYearOut)
# def create_year(data: schemas.AcademicYearCreate, db: Session = Depends(get_db)):
#     return crud.create_academic_year(db, data)

# @router.get("/academic_year/", response_model=list[schemas.AcademicYearOut])
# def list_years(db: Session = Depends(get_db)):
#     return crud.get_all_academic_years(db)

# @router.get("/academic_year/{id}", response_model=schemas.AcademicYearOut)
# def get_year(id: int, db: Session = Depends(get_db)):
#     year = crud.get_academic_year_by_id(db, id)
#     if not year:
#         raise HTTPException(status_code=404, detail="Academic year not found")
#     return year

# @router.put("/academic_year/{id}", response_model=schemas.AcademicYearOut)
# def update_year(id: int, data: schemas.AcademicYearUpdate, db: Session = Depends(get_db)):
#     updated = crud.update_academic_year(db, id, data)
#     if not updated:
#         raise HTTPException(status_code=404, detail="Academic year not found")
#     return updated

# @router.delete("/academic_year/{id}")
# def delete_year(id: int, db: Session = Depends(get_db)):
#     deleted = crud.delete_academic_year(db, id)
#     if not deleted:
#         raise HTTPException(status_code=404, detail="Academic year not found")
#     return {"message": "Academic year deleted successfully"}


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