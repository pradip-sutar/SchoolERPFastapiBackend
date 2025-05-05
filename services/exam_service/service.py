from typing import List, Optional
from sqlalchemy.orm import Session
from . import repository, schemas

################################### Invigilators ###############################

class InvigilatorService:
    def __init__(self, db: Session):
        self.repo = repository.InvigilatorRepository(db)

    def list_invigilators(self):
        return self.repo.get_all()

    def get_invigilator(self, invigilator_id: int):
        return self.repo.get_by_id(invigilator_id)

    def create_invigilator(self, invigilator_data: schemas.InvigilatorCreate):
        return self.repo.create(invigilator_data)

    def update_invigilator(self, invigilator_id: int, update_data: schemas.InvigilatorUpdate):
        return self.repo.update(invigilator_id, update_data)

    def delete_invigilator(self, invigilator_id: int):
        return self.repo.delete(invigilator_id)

################################## Hall Ticket ################################

class HallTicketService:
    def __init__(self, db: Session):
        self.repo = repository.HallTicketRepository(db)

    def create_ticket(self, data: schemas.HallTicketCreate):
        return self.repo.create(data)

    def get_all_tickets(self):
        return self.repo.get_all()

    def get_ticket_by_id(self, ticket_id: int):
        return self.repo.get_by_id(ticket_id)

    def update_ticket(self, ticket_id: int, data: schemas.HallTicketUpdate):
        return self.repo.update(ticket_id, data)

    def delete_ticket(self, ticket_id: int):
        return self.repo.delete(ticket_id)
    
################################# Mark ##############################

class MarkService:
    def __init__(self, db: Session):
        self.repo = repository.MarkRepository(db)

    def create_mark(self, data: schemas.MarkCreate):
        return self.repo.create(data)

    def get_all_marks(self):
        return self.repo.get_all()

    def get_mark_by_id(self, mark_id: int):
        return self.repo.get_by_id(mark_id)

    def update_mark(self, mark_id: int, data: schemas.MarkUpdate):
        return self.repo.update(mark_id, data)

    def delete_mark(self, mark_id: int):
        return self.repo.delete(mark_id)

######################### result #####################################

class ResultService:
    def __init__(self, db: Session):
        self.repo = repository.ResultRepository(db)

    def create_result(self, data: schemas.ResultCreate) -> schemas.ResultOut:
        return self.repo.create_result(data)

    def get_all_results(self) -> List[schemas.ResultOut]:
        return self.repo.get_all_results()

    def get_result_by_id(self, result_id: int) -> Optional[schemas.ResultOut]:
        return self.repo.get_result_by_id(result_id)

    def update_result(self, result_id: int, data: schemas.ResultUpdate) -> Optional[schemas.ResultOut]:
        return self.repo.update_result(result_id, data)

    def delete_result(self, result_id: int) -> bool:
        return self.repo.delete_result(result_id)

###################### question Bank ###############################

class QuestionBankService:
    def __init__(self, db: Session):
        self.repository = repository.QuestionBankRepository(db)

    def get_all_questions(self):
        return self.repository.get_all()

    def get_question_by_id(self, question_id: int):
        return self.repository.get_by_id(question_id)

    def create_question(self, question_create: schemas.QuestionBankCreate):
        return self.repository.create(question_create)

    def update_question(self, question_id: int, question_update: schemas.QuestionBankUpdate):
        return self.repository.update(question_id, question_update)

    def delete_question(self, question_id: int):
        return self.repository.delete(question_id)