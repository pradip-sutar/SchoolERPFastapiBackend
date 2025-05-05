from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.database import get_db
from . import service, schemas

router = APIRouter(tags=["Exam"])

################################### Invigilators ###############################

@router.get("/invigilators/", response_model=list[schemas.InvigilatorOut])
def list_invigilators(db: Session = Depends(get_db)):
    return service.InvigilatorService(db).list_invigilators()

@router.get("/invigilators/{invigilator_id}", response_model=schemas.InvigilatorOut)
def get_invigilator(invigilator_id: int, db: Session = Depends(get_db)):
    result = service.InvigilatorService(db).get_invigilator(invigilator_id)
    if not result:
        raise HTTPException(status_code=404, detail="Invigilator not found")
    return result

@router.post("/invigilators/", response_model=schemas.InvigilatorOut)
def create_invigilator(data: schemas.InvigilatorCreate, db: Session = Depends(get_db)):
    return service.InvigilatorService(db).create_invigilator(data)

@router.put("/invigilators/{invigilator_id}", response_model=schemas.InvigilatorOut)
def update_invigilator(invigilator_id: int, data: schemas.InvigilatorUpdate, db: Session = Depends(get_db)):
    result = service.InvigilatorService(db).update_invigilator(invigilator_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Invigilator not found")
    return result

@router.delete("/invigilators/{invigilator_id}")
def delete_invigilator(invigilator_id: int, db: Session = Depends(get_db)):
    result = service.InvigilatorService(db).delete_invigilator(invigilator_id)
    if not result:
        raise HTTPException(status_code=404, detail="Invigilator not found")
    return {"detail": "Invigilator deleted successfully"}

################################## Hall Ticket ################################

@router.post("/hall-ticket/", response_model=schemas.HallTicketOut)
def create_hall_ticket(data: schemas.HallTicketCreate, db: Session = Depends(get_db)):
    return service.HallTicketService(db).create_ticket(data)

@router.get("/hall-ticket/", response_model=list[schemas.HallTicketOut])
def get_all_hall_tickets(db: Session = Depends(get_db)):
    return service.HallTicketService(db).get_all_tickets()

@router.get("/hall-ticket/{ticket_id}", response_model=schemas.HallTicketOut)
def get_hall_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = service.HallTicketService(db).get_ticket_by_id(ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail="Hall Ticket not found")
    return ticket

@router.put("/hall-ticket/{ticket_id}", response_model=schemas.HallTicketOut)
def update_hall_ticket(ticket_id: int, data: schemas.HallTicketUpdate, db: Session = Depends(get_db)):
    updated = service.HallTicketService(db).update_ticket(ticket_id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Hall Ticket not found")
    return updated

@router.delete("/hall-ticket/{ticket_id}")
def delete_hall_ticket(ticket_id: int, db: Session = Depends(get_db)):
    success = service.HallTicketService(db).delete_ticket(ticket_id)
    if not success:
        raise HTTPException(status_code=404, detail="Hall Ticket not found")
    return {"detail": "Hall Ticket deleted successfully"}

################################# Mark ##############################

@router.post("/marks/", response_model=schemas.MarkOut)
def create_mark(data: schemas.MarkCreate, db: Session = Depends(get_db)):
    return service.MarkService(db).create_mark(data)

@router.get("/marks/", response_model=list[schemas.MarkOut])
def get_all_marks(db: Session = Depends(get_db)):
    return service.MarkService(db).get_all_marks()

@router.get("/marks/{mark_id}", response_model=schemas.MarkOut)
def get_mark_by_id(mark_id: int, db: Session = Depends(get_db)):
    mark = service.MarkService(db).get_mark_by_id(mark_id)
    if not mark:
        raise HTTPException(status_code=404, detail="Mark not found")
    return mark

@router.put("/marks/{mark_id}", response_model=schemas.MarkOut)
def update_mark(mark_id: int, data: schemas.MarkUpdate, db: Session = Depends(get_db)):
    updated = service.MarkService(db).update_mark(mark_id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Mark not found")
    return updated

@router.delete("/marks/{mark_id}")
def delete_mark(mark_id: int, db: Session = Depends(get_db)):
    success = service.MarkService(db).delete_mark(mark_id)
    if not success:
        raise HTTPException(status_code=404, detail="Mark not found")
    return {"detail": "Mark deleted successfully"}

######################### result #####################################

@router.post("/result/", response_model=schemas.ResultOut)
def create_result(data: schemas.ResultCreate, db: Session = Depends(get_db)):
    return service.ResultService(db).create_result(data)

@router.get("/result/", response_model=list[schemas.ResultOut])
def get_all_results(db: Session = Depends(get_db)):
    return service.ResultService(db).get_all_results()

@router.get("/result/{result_id}", response_model=schemas.ResultOut)
def get_result_by_id(result_id: int, db: Session = Depends(get_db)):
    result = service.ResultService(db).get_result_by_id(result_id)
    if not result:
        raise HTTPException(status_code=404, detail="Result not found")
    return result

@router.put("/result/{result_id}", response_model=schemas.ResultOut)
def update_result(result_id: int, data: schemas.ResultUpdate, db: Session = Depends(get_db)):
    updated = service.ResultService(db).update_result(result_id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Result not found")
    return updated

@router.delete("/result/{result_id}")
def delete_result(result_id: int, db: Session = Depends(get_db)):
    deleted = service.ResultService(db).delete_result(result_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Result not found")
    return {"detail": "Result deleted successfully"}

######################################## question Bank ###############################


@router.post("/question-bank/", response_model=schemas.QuestionBank)
def create_question(data: schemas.QuestionBankCreate, db: Session = Depends(get_db)):
    return service.QuestionBankService(db).create_question(data)

@router.get("/question-bank/", response_model=List[schemas.QuestionBank])
def get_all_questions(db: Session = Depends(get_db)):
    return service.QuestionBankService(db).get_all_questions()

@router.get("/question-bank/{question_id}", response_model=schemas.QuestionBank)
def get_question_by_id(question_id: int, db: Session = Depends(get_db)):
    question = service.QuestionBankService(db).get_question_by_id(question_id)
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    return question

@router.put("/question-bank/{question_id}", response_model=schemas.QuestionBank)
def update_question(question_id: int, data: schemas.QuestionBankUpdate, db: Session = Depends(get_db)):
    updated = service.QuestionBankService(db).update_question(question_id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Question not found")
    return updated

@router.delete("/question-bank/{question_id}")
def delete_question(question_id: int, db: Session = Depends(get_db)):
    deleted = service.QuestionBankService(db).delete_question(question_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Question not found")
    return {"detail": "Question deleted successfully"}