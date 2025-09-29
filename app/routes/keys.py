from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session
from fastapi import Depends

from app.db.session import get_db
from app.models.models import User
from app.schemas.schemas import KeyBundleOut

router = APIRouter()


@router.get("/fetch/{user_id}", response_model=KeyBundleOut)
def fetch_keys(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return KeyBundleOut(
        identity_key=user.identity_key,
        signed_prekey=user.signed_prekey,
        one_time_prekeys=user.one_time_prekeys or [],
    )

