from sqlalchemy import Column, Integer, String, ForeignKey , DateTime, Boolean, Text
from sqlalchemy.orm import relationship
from db.database import Base
from sqlalchemy.sql import func


################################### Syllabus_Unit ################################

class SyllabusUnit(Base):
    __tablename__ = "syllabus_units"

    id = Column(Integer, primary_key=True, index=True)
    syllabus_id = Column(Integer, ForeignKey("syllabus.id"))
    unit_no = Column(Integer)
    unit_name = Column(String)

    syllabus = relationship("Syllabus", back_populates="syllabus_units")
    topics = relationship("Topic", back_populates="syllabus_unit")

############################ Topic #############################

class Topic(Base):
    __tablename__ = "topics"

    id = Column(Integer, primary_key=True, index=True)
    syllabus_unit_id = Column(Integer, ForeignKey("syllabus_units.id"), nullable=False)
    topic_number = Column(Integer, nullable=False)
    topic_name = Column(String, index=True, nullable=False)
    objective = Column(String, nullable=True)

    syllabus_unit = relationship("SyllabusUnit", back_populates="topics")
    reference_study_materials = relationship("ReferenceStudyMaterial", back_populates="topic")

############################ Assignment Strategy ###########################

class AssignmentStrategy(Base):
    __tablename__ = "assignment_strategy"

    id = Column(Integer, primary_key=True, index=True)
    strategy_name = Column(String, nullable=False, unique=True)
    description = Column(String, nullable=True)
    evaluation_criteria = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

################################# Reference Study Material ##########################

class ReferenceStudyMaterial(Base):
    __tablename__ = "reference_study_materials"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True, nullable=False)
    description = Column(Text, nullable=True)
    file_url = Column(String, nullable=False)
    topic_id = Column(Integer, ForeignKey("topics.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    topic = relationship("Topic", back_populates="reference_study_materials")
