# app/api/v1/admin.py
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.user import User
from app.models.celery_log import CeleryLog
from app.api.dependencies import get_current_admin_user

router = APIRouter(
    prefix="/admin",
    tags=["admin"],
    dependencies=[Depends(get_current_admin_user)]
)

# ---------------- Users List ----------------
@router.get("/users")
def get_users(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 10,
    search: str = Query(default="", description="Search by email"),
    active: bool | None = Query(default=None, description="Filter by active status")
):
    query = db.query(User)
    
    if search:
        query = query.filter(User.email.ilike(f"%{search}%"))
    
    if active is not None:
        query = query.filter(User.is_active == active)
    
    return query.offset(skip).limit(limit).all()


# ---------------- Deactivate User ----------------
@router.patch("/users/{user_id}/deactivate")
def deactivate_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user.is_active = False
    db.commit()
    return {"msg": f"User {user.email} deactivated"}


# ---------------- Celery Logs ----------------
@router.get("/celery-logs")
def get_celery_logs(db: Session = Depends(get_db)):
    logs = db.query(CeleryLog).order_by(CeleryLog.created_at.desc()).limit(10).all()
    return logs
