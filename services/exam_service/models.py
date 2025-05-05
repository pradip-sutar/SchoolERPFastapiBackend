from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from db.database import Base
from services.master_service.models import *
from services.teacher_service.models import *

################################### Invigilators ###############################

class Invigilator(Base):
    __tablename__ = "invigilators"

    id = Column(Integer, primary_key=True, index=True)

    exam_id = Column(Integer, ForeignKey("exams.id"), nullable=False)  # FK to master_service.exam
    teacher_id = Column(Integer, ForeignKey("teachers.id"), nullable=False)  # FK to teacher_service.teachers
    room_id = Column(Integer, ForeignKey("infrastructure.id"), nullable=False)  # FK to infrastructure table

    duty_status = Column(String, default="assigned")

    # Relationships
    exam = relationship("Exam", back_populates="invigilators")
    teacher = relationship("Teacher", back_populates="invigilators")
    room = relationship("Infrastructure", back_populates="invigilators")

################################## Hall Ticket ################################

class HallTicket(Base):
    __tablename__ = "hall_tickets"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.admission_no"), nullable=False)
    exam_id = Column(Integer, ForeignKey("exams.id"), nullable=False)
    
    hall_ticket_no = Column(String, unique=True, index=True, nullable=False)
    issue_date = Column(DateTime, default=datetime.utcnow)
    status = Column(String, default="issued")  # issued, cancelled, etc.

    students = relationship("Student", back_populates="hall_tickets")
    exam = relationship("Exam", back_populates="hall_tickets")

################################# Mark ##############################

class Marks(Base):
    __tablename__ = "marks"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.admission_no"))
    exam_id = Column(Integer, ForeignKey("exams.id"))
    subject_id = Column(Integer, ForeignKey("subjects.id"))

    marks_obtained = Column(Float)
    max_marks = Column(Float)
    grade = Column(String)
    status = Column(String)

    created_at = Column(DateTime, default=datetime.utcnow)

    students = relationship("Student", back_populates="marks")
    exam = relationship("Exam", back_populates="marks")
    subject = relationship("Subject", back_populates="marks")

######################### result #####################################

class Result(Base):
    __tablename__ = "results"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.admission_no"), nullable=False)
    exam_id = Column(Integer, ForeignKey("exams.id"), nullable=False)
    
    total_marks = Column(Float, nullable=False)
    max_marks = Column(Float, nullable=False)
    percentage = Column(Float)
    grade = Column(String(10))
    status = Column(String(20))  # e.g., "Pass", "Fail"
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    students = relationship("Student", back_populates="results")
    exam = relationship("Exam", back_populates="results")

##################### question Bank ###############################

class QuestionBank(Base):
    __tablename__ = "question_bank"

    id = Column(Integer, primary_key=True, index=True)
    question_text = Column(Text, nullable=False)  # The actual question text
    question_type = Column(String(20), nullable=False)  # e.g., "Multiple Choice", "True/False", "Short Answer"
    difficulty_level = Column(String(20), nullable=False)  # e.g., "Easy", "Medium", "Hard"
    correct_answer = Column(Text, nullable=False)  # Correct answer for the question
    options = Column(Text, nullable=True)  # Options for MCQ (JSON format, or a comma-separated string, etc.)
    answer_explanation = Column(Text, nullable=True)  # Explanation for the answer, if needed

    subject_id = Column(Integer, ForeignKey("subjects.id", ondelete="SET NULL"), nullable=True)
    teacher_id = Column(Integer, ForeignKey("teachers.id", ondelete="SET NULL"), nullable=True)
    exam_type = Column(String(50), nullable=True)  # The type of exam this question belongs to, e.g., "Midterm", "Final"
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    subject = relationship("Subject", back_populates="questions")  # Assuming you have a Subject model
    teacher = relationship("Teacher", back_populates="questions")  # Assuming you have a Teacher model