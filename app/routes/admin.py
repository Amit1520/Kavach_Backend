from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.db.session import get_db
from app.models.models import Message, MessageLog, SystemCheck

router = APIRouter()


@router.get("/logs")
def get_logs(db: Session = Depends(get_db), admin: bool = False):
    if not admin:
        raise HTTPException(status_code=403, detail="Admin only")
    total_messages = db.query(func.count(Message.id)).scalar() or 0
    total_logs = db.query(func.count(MessageLog.id)).scalar() or 0
    total_checks = db.query(func.count(SystemCheck.id)).scalar() or 0
    return {
        "total_messages": total_messages,
        "total_logs": total_logs,
        "total_system_checks": total_checks,
    }

