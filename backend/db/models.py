import uuid
from datetime import datetime
from sqlalchemy import Column, DateTime, ForeignKey, String, Text, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from .session import Base


class Experiment(Base):
    __tablename__ = "experiments"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    engines = Column(Text, nullable=False)
    params = Column(JSON, nullable=True)

    ocr_results = relationship("OCRResult", back_populates="experiment", cascade="all, delete-orphan")
    evaluations = relationship("EvaluationResult", back_populates="experiment", cascade="all, delete-orphan")


class OCRResult(Base):
    __tablename__ = "ocr_results"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    experiment_id = Column(UUID(as_uuid=True), ForeignKey("experiments.id"), nullable=False)
    engine = Column(String(50), nullable=False)
    text = Column(Text, nullable=False)
    confidence = Column(String(50), nullable=True)
    meta = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    experiment = relationship("Experiment", back_populates="ocr_results")
    evaluations = relationship("EvaluationResult", back_populates="ocr_result", cascade="all, delete-orphan")


class EvaluationResult(Base):
    __tablename__ = "evaluation_results"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    experiment_id = Column(UUID(as_uuid=True), ForeignKey("experiments.id"), nullable=False)
    ocr_result_id = Column(UUID(as_uuid=True), ForeignKey("ocr_results.id"), nullable=False)
    metrics = Column(JSON, nullable=False)
    details = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    experiment = relationship("Experiment", back_populates="evaluations")
    ocr_result = relationship("OCRResult", back_populates="evaluations")
