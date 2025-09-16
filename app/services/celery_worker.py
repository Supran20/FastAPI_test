# app/services/celery_worker.py
from app.db.session import get_db
from app.models.celery_log import CeleryLog
from celery import Celery

celery = Celery("worker", broker="redis://redis:6379/0")

@celery.task
def sample_task(msg: str):
    db = next(get_db())
    log = CeleryLog(message=msg)
    db.add(log)
    db.commit()
