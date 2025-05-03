from sqlalchemy import Column, ForeignKey, Integer, String, Text, DateTime,Enum
from sqlalchemy.sql import func
from db.database import Base
from sqlalchemy.orm import relationship
from datetime import datetime
import enum

################################ certificate_template model ################################

class CertificateTemplate(Base):
    __tablename__ = "certificate_templates"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)  # Template name (e.g., "Participation", "Excellence")
    description = Column(Text, nullable=True)   # Short description of the template
    content = Column(Text, nullable=False)      # Template content with placeholders like {{name}}, {{date}}, etc.
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    certificates = relationship("Certificate", back_populates="template")
    certificate_requests = relationship("CertificateRequest", back_populates="template")

################################ certificate ##################################

class Certificate(Base):
    __tablename__ = "certificates"

    id = Column(Integer, primary_key=True, index=True)
    template_id = Column(Integer, ForeignKey("certificate_templates.id"), nullable=False)
    student_id = Column(Integer, ForeignKey("students.admission_no"), nullable=False)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    issued_date = Column(DateTime(timezone=True), server_default=func.now())
    issued_by = Column(String(100), nullable=False)
    file_path = Column(String(255), nullable=True)

    template = relationship("CertificateTemplate", back_populates="certificates")
    students = relationship("Student", back_populates="certificates")
    course = relationship("Course", back_populates="certificates")
    verifications = relationship("CertificateVerification", back_populates="certificates")

################################## certificate request #############################

class RequestStatus(str, enum.Enum):
    pending = "pending"
    approved = "approved"
    rejected = "rejected"


class CertificateRequest(Base):
    __tablename__ = "certificate_requests"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.admission_no"))
    certificate_template_id = Column(Integer, ForeignKey("certificate_templates.id"))
    request_reason = Column(String)
    status = Column(Enum(RequestStatus), default=RequestStatus.pending)
    requested_on = Column(DateTime, default=datetime.utcnow)

    students = relationship("Student", back_populates="certificate_requests")
    template = relationship("CertificateTemplate", back_populates="certificate_requests")

########################## certificate verification #############################

class CertificateVerification(Base):
    __tablename__ = "certificate_verifications"

    id = Column(Integer, primary_key=True, index=True)
    certificate_id = Column(Integer, ForeignKey("certificates.id"), nullable=False)
    verified_at = Column(DateTime, default=datetime.utcnow)
    verified_by = Column(String, nullable=False)

    certificates = relationship("Certificate", back_populates="verifications")