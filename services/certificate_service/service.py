from sqlalchemy.orm import Session
from . import repository, schemas

class CertificateTemplateService:
    def __init__(self, db: Session):
        self.repo = repository.CertificateTemplateRepository(db)

    def list_templates(self):
        return self.repo.get_all()

    def get_template(self, template_id: int):
        return self.repo.get_by_id(template_id)

    def create_template(self, data: schemas.CertificateTemplateCreate):
        return self.repo.create(data)

    def update_template(self, template_id: int, data: schemas.CertificateTemplateUpdate):
        return self.repo.update(template_id, data)

    def delete_template(self, template_id: int):
        return self.repo.delete(template_id)

################################### certificate ##################################

class CertificateService:
    def __init__(self, db: Session):
        self.repo = repository.CertificateRepository(db)

    def list_certificates(self):
        return self.repo.get_all()

    def get_certificate(self, certificate_id: int):
        return self.repo.get_by_id(certificate_id)

    def create_certificate(self, data: schemas.CertificateCreate):
        return self.repo.create(data)

    def update_certificate(self, certificate_id: int, data: schemas.CertificateUpdate):
        return self.repo.update(certificate_id, data)

    def delete_certificate(self, certificate_id: int):
        return self.repo.delete(certificate_id)
    
################################### certificate request #############################


class CertificateRequestService:
    def __init__(self, db: Session):
        self.repo = repository.CertificateRequestRepository(db)

    def list_requests(self):
        return self.repo.get_all()

    def get_request(self, request_id: int):
        return self.repo.get_by_id(request_id)

    def create_request(self, data: schemas.CertificateRequestCreate):
        return self.repo.create(data)

    def update_status(self, request_id: int, data: schemas.CertificateRequestUpdate):
        return self.repo.update_status(request_id, data)

    def delete_request(self, request_id: int):
        return self.repo.delete(request_id)
    
############################################### certificate verification #############################

class CertificateVerificationService:
    def __init__(self, db: Session):
        self.repo = repository.CertificateVerificationRepository(db)

    def create_verification(self, data: schemas.CertificateVerificationCreate):
        return self.repo.create(data)

    def get_by_id(self, verification_id: int):
        return self.repo.get_by_id(verification_id)

    def list_all(self):
        return self.repo.list_all()