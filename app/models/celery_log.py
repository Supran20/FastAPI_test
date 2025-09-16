# app/models/celery_log.py
from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from .base import Base

class CeleryLog(Base):
    __tablename__ = "celery_logs"

    id = Column(Integer, primary_key=True)
    message = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
