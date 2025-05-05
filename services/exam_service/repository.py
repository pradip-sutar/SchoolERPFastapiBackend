from typing import List
from sqlalchemy.orm import Session
from . import models, schemas

################################### Invigilators ###############################

class InvigilatorRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.Invigilator).all()

    def get_by_id(self, invigilator_id: int):
        return self.db.query(models.Invigilator).filter(models.Invigilator.id == invigilator_id).first()

    def create(self, invigilator: schemas.InvigilatorCreate):
        db_invigilator = models.Invigilator(**invigilator.dict())
        self.db.add(db_invigilator)
        self.db.commit()
        self.db.refresh(db_invigilator)
        return db_invigilator

    def update(self, invigilator_id: int, invigilator_data: schemas.InvigilatorUpdate):
        db_invigilator = self.get_by_id(invigilator_id)
        if not db_invigilator:
            return None
        for key, value in invigilator_data.dict(exclude_unset=True).items():
            setattr(db_invigilator, key, value)
        self.db.commit()
        self.db.refresh(db_invigilator)
        return db_invigilator

    def delete(self, invigilator_id: int):
        db_invigilator = self.get_by_id(invigilator_id)
        if not db_invigilator:
            return None
        self.db.delete(db_invigilator)
        self.db.commit()
        return db_invigilator

################################## Hall Ticket ################################

class HallTicketRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, data: schemas.HallTicketCreate) -> models.HallTicket:
        ticket = models.HallTicket(**data.dict())
        self.db.add(ticket)
        self.db.commit()
        self.db.refresh(ticket)
        return ticket

    def get_all(self) -> list[models.HallTicket]:
        return self.db.query(models.HallTicket).all()

    def get_by_id(self, ticket_id: int) -> models.HallTicket | None:
        return self.db.query(models.HallTicket).filter(models.HallTicket.id == ticket_id).first()

    def update(self, ticket_id: int, data: schemas.HallTicketUpdate) -> models.HallTicket | None:
        ticket = self.get_by_id(ticket_id)
        if not ticket:
            return None
        for key, value in data.dict(exclude_unset=True).items():
            setattr(ticket, key, value)
        self.db.commit()
        self.db.refresh(ticket)
        return ticket

    def delete(self, ticket_id: int) -> bool:
        ticket = self.get_by_id(ticket_id)
        if not ticket:
            return False
        self.db.delete(ticket)
        self.db.commit()
        return True
    
################################# Mark ##############################

class MarkRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, mark_data: schemas.MarkCreate) -> models.Marks:
        new_mark = models.Marks(**mark_data.dict())
        self.db.add(new_mark)
        self.db.commit()
        self.db.refresh(new_mark)
        return new_mark

    def get_all(self) -> List[models.Marks]:
        return self.db.query(models.Marks).all()

    def get_by_id(self, mark_id: int) -> models.Marks:
        return self.db.query(models.Marks).filter(models.Marks.id == mark_id).first()

    def update(self, mark_id: int, mark_data: schemas.MarkUpdate) -> models.Marks:
        mark = self.db.query(models.Marks).filter(models.Marks.id == mark_id).first()
        if mark:
            for key, value in mark_data.dict(exclude_unset=True).items():
                setattr(mark, key, value)
            self.db.commit()
            self.db.refresh(mark)
        return mark

    def delete(self, mark_id: int) -> bool:
        mark = self.db.query(models.Marks).filter(models.Marks.id == mark_id).first()
        if mark:
            self.db.delete(mark)
            self.db.commit()
            return True
        return False
    
######################### result #####################################

class ResultRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_result(self, data: schemas.ResultCreate):
        result = models.Result(**data.dict())
        self.db.add(result)
        self.db.commit()
        self.db.refresh(result)
        return result

    def get_all_results(self):
        return self.db.query(models.Result).all()

    def get_result_by_id(self, result_id: int):
        return self.db.query(models.Result).filter(models.Result.id == result_id).first()

    def update_result(self, result_id: int, data: schemas.ResultUpdate):
        result = self.get_result_by_id(result_id)
        if not result:
            return None
        for field, value in data.dict().items():
            setattr(result, field, value)
        self.db.commit()
        self.db.refresh(result)
        return result

    def delete_result(self, result_id: int):
        result = self.get_result_by_id(result_id)
        if not result:
            return False
        self.db.delete(result)
        self.db.commit()
        return True

###################### question Bank ###############################

class QuestionBankRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.QuestionBank).all()

    def get_by_id(self, question_id: int):
        return self.db.query(models.QuestionBank).filter(models.QuestionBank.id == question_id).first()

    def create(self, question: schemas.QuestionBankCreate):
        db_question = models.QuestionBank(**question.dict())
        self.db.add(db_question)
        self.db.commit()
        self.db.refresh(db_question)
        return db_question

    def update(self, question_id: int, question: schemas.QuestionBankUpdate):
        db_question = self.db.query(models.QuestionBank).filter(models.QuestionBank.id == question_id).first()
        if db_question:
            for key, value in question.dict(exclude_unset=True).items():
                setattr(db_question, key, value)
            self.db.commit()
            self.db.refresh(db_question)
            return db_question
        return None

    def delete(self, question_id: int):
        db_question = self.db.query(models.QuestionBank).filter(models.QuestionBank.id == question_id).first()
        if db_question:
            self.db.delete(db_question)
            self.db.commit()
            return db_question
        return None