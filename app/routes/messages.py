from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.db.session import get_db
from app.models.models import Message, MessageLog
from app.schemas.schemas import MessageIn, MessageOut
from app.deps import get_current_user

router = APIRouter()


@router.post("/send", response_model=MessageOut)
def send_message(payload: MessageIn, db: Session = Depends(get_db), user=Depends(get_current_user)):
    if not payload.receiver_id and not payload.group_id:
        raise HTTPException(status_code=400, detail="receiver_id or group_id required")
    msg = Message(
        sender_id=user.id,
        receiver_id=payload.receiver_id,
        group_id=payload.group_id,
        ciphertext=payload.ciphertext,
        media_url=payload.media_url,
        status="sent",
    )
    db.add(msg)
    db.flush()
    db.add(MessageLog(message_id=msg.id, user_id=user.id, event="sent"))
    db.commit()
    db.refresh(msg)
    return msg


@router.get("/fetch", response_model=List[MessageOut])
def fetch_messages(db: Session = Depends(get_db), user=Depends(get_current_user)):
    messages = (
        db.query(Message)
        .filter((Message.receiver_id == user.id) | (Message.sender_id == user.id))
        .order_by(Message.timestamp.desc())
        .limit(200)
        .all()
    )
    return messages

