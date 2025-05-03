from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from db.database import get_db
from . import schemas, service

router = APIRouter(tags=["Certificate"])

@router.get("/certificate-template/", response_model=list[schemas.CertificateTemplateOut])
def list_templates(db: Session = Depends(get_db)):
    return service.CertificateTemplateService(db).list_templates()

@router.get("/certificate-template/{template_id}", response_model=schemas.CertificateTemplateOut)
def get_template(template_id: int, db: Session = Depends(get_db)):
    result = service.CertificateTemplateService(db).get_template(template_id)
    if not result:
        raise HTTPException(status_code=404, detail="Template not found")
    return result

@router.post("/certificate-template/", response_model=schemas.CertificateTemplateOut, status_code=status.HTTP_201_CREATED)
def create_template(data: schemas.CertificateTemplateCreate, db: Session = Depends(get_db)):
    return service.CertificateTemplateService(db).create_template(data)

@router.put("/certificate-template/{template_id}", response_model=schemas.CertificateTemplateOut)
def update_template(template_id: int, data: schemas.CertificateTemplateUpdate, db: Session = Depends(get_db)):
    result = service.CertificateTemplateService(db).update_template(template_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Template not found")
    return result

@router.delete("/certificate-template/{template_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_template(template_id: int, db: Session = Depends(get_db)):
    result = service.CertificateTemplateService(db).delete_template(template_id)
    if not result:
        raise HTTPException(status_code=404, detail="Template not found")
    
########################################### certificate ###############################

@router.get("/certificate/", response_model=list[schemas.CertificateOut])
def list_certificates(db: Session = Depends(get_db)):
    return service.CertificateService(db).list_certificates()

@router.get("/certificate/{certificate_id}", response_model=schemas.CertificateOut)
def get_certificate(certificate_id: int, db: Session = Depends(get_db)):
    cert = service.CertificateService(db).get_certificate(certificate_id)
    if not cert:
        raise HTTPException(status_code=404, detail="Certificate not found")
    return cert

@router.post("/certificate/", response_model=schemas.CertificateOut, status_code=status.HTTP_201_CREATED)
def create_certificate(data: schemas.CertificateCreate, db: Session = Depends(get_db)):
    return service.CertificateService(db).create_certificate(data)

@router.put("/certificate/{certificate_id}", response_model=schemas.CertificateOut)
def update_certificate(certificate_id: int, data: schemas.CertificateUpdate, db: Session = Depends(get_db)):
    cert = service.CertificateService(db).update_certificate(certificate_id, data)
    if not cert:
        raise HTTPException(status_code=404, detail="Certificate not found")
    return cert

@router.delete("/certificate/{certificate_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_certificate(certificate_id: int, db: Session = Depends(get_db)):
    cert = service.CertificateService(db).delete_certificate(certificate_id)
    if not cert:
        raise HTTPException(status_code=404, detail="Certificate not found")
    return {"detail": "Deleted successfully"}

############################################ certificate request ###############################

@router.get("/certificate-request/", response_model=list[schemas.CertificateRequestOut])
def list_requests(db: Session = Depends(get_db)):
    return service.CertificateRequestService(db).list_requests()

@router.get("/certificate-request/{request_id}", response_model=schemas.CertificateRequestOut)
def get_request(request_id: int, db: Session = Depends(get_db)):
    request = service.CertificateRequestService(db).get_request(request_id)
    if not request:
        raise HTTPException(status_code=404, detail="Request not found")
    return request

@router.post("/certificate-request/", response_model=schemas.CertificateRequestOut, status_code=status.HTTP_201_CREATED)
def create_request(data: schemas.CertificateRequestCreate, db: Session = Depends(get_db)):
    return service.CertificateRequestService(db).create_request(data)

@router.put("/certificate-request/{request_id}", response_model=schemas.CertificateRequestOut)
def update_status(request_id: int, data: schemas.CertificateRequestUpdate, db: Session = Depends(get_db)):
    updated = service.CertificateRequestService(db).update_status(request_id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Request not found")
    return updated

@router.delete("/certificate-request/{request_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_request(request_id: int, db: Session = Depends(get_db)):
    deleted = service.CertificateRequestService(db).delete_request(request_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Request not found")
    return {"detail": "Deleted successfully"}

####################################################### certificate verification ###############################

@router.post("/certificate-verification/", response_model=schemas.CertificateVerificationOut, status_code=status.HTTP_201_CREATED)
def create_verification(data: schemas.CertificateVerificationCreate, db: Session = Depends(get_db)):
    return service.CertificateVerificationService(db).create_verification(data)

@router.get("/certificate-verification/", response_model=list[schemas.CertificateVerificationOut])
def list_verifications(db: Session = Depends(get_db)):
    return service.CertificateVerificationService(db).list_all()

@router.get("/certificate-verification/{verification_id}", response_model=schemas.CertificateVerificationOut)
def get_verification_by_id(verification_id: int, db: Session = Depends(get_db)):
    verification = service.CertificateVerificationService(db).get_by_id(verification_id)
    if not verification:
        raise HTTPException(status_code=404, detail="Verification not found")
    return verification