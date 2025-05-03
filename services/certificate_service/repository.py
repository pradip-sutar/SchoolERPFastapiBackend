from sqlalchemy.orm import Session
from . import models, schemas

class CertificateTemplateRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.CertificateTemplate).all()

    def get_by_id(self, template_id: int):
        return self.db.query(models.CertificateTemplate).filter(models.CertificateTemplate.id == template_id).first()

    def create(self, template: schemas.CertificateTemplateCreate):
        db_template = models.CertificateTemplate(**template.dict())
        self.db.add(db_template)
        self.db.commit()
        self.db.refresh(db_template)
        return db_template

    def update(self, template_id: int, data: schemas.CertificateTemplateUpdate):
        db_template = self.get_by_id(template_id)
        if not db_template:
            return None
        for key, value in data.dict(exclude_unset=True).items():
            setattr(db_template, key, value)
        self.db.commit()
        self.db.refresh(db_template)
        return db_template

    def delete(self, template_id: int):
        db_template = self.get_by_id(template_id)
        if not db_template:
            return None
        self.db.delete(db_template)
        self.db.commit()
        return db_template

################################## certificate ##################################

class CertificateRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.Certificate).all()

    def get_by_id(self, certificate_id: int):
        return self.db.query(models.Certificate).filter(models.Certificate.id == certificate_id).first()

    def create(self, data: schemas.CertificateCreate):
        certificate = models.Certificate(**data.dict())
        self.db.add(certificate)
        self.db.commit()
        self.db.refresh(certificate)
        return certificate

    def update(self, certificate_id: int, data: schemas.CertificateUpdate):
        certificate = self.get_by_id(certificate_id)
        if not certificate:
            return None
        for key, value in data.dict(exclude_unset=True).items():
            setattr(certificate, key, value)
        self.db.commit()
        self.db.refresh(certificate)
        return certificate

    def delete(self, certificate_id: int):
        certificate = self.get_by_id(certificate_id)
        if not certificate:
            return None
        self.db.delete(certificate)
        self.db.commit()
        return certificate
    
################################### certificate request #############################


class CertificateRequestRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(models.CertificateRequest).all()

    def get_by_id(self, request_id: int):
        return self.db.query(models.CertificateRequest).filter(models.CertificateRequest.id == request_id).first()

    def create(self, data: schemas.CertificateRequestCreate):
        request = models.CertificateRequest(**data.dict())
        self.db.add(request)
        self.db.commit()
        self.db.refresh(request)
        return request

    def update_status(self, request_id: int, data: schemas.CertificateRequestUpdate):
        request = self.get_by_id(request_id)
        if not request:
            return None
        request.status = data.status
        self.db.commit()
        self.db.refresh(request)
        return request

    def delete(self, request_id: int):
        request = self.get_by_id(request_id)
        if not request:
            return None
        self.db.delete(request)
        self.db.commit()
        return request
#################################################### certificate verification #############################

class CertificateVerificationRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, data: schemas.CertificateVerificationCreate):
        verification = models.CertificateVerification(**data.dict())
        self.db.add(verification)
        self.db.commit()
        self.db.refresh(verification)
        return verification

    def get_by_id(self, verification_id: int):
        return self.db.query(models.CertificateVerification).filter(
            models.CertificateVerification.id == verification_id
        ).first()

    def list_all(self):
        return self.db.query(models.CertificateVerification).all()