from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import datetime

from app.db.session import get_db
from app.models.models import Device, SystemCheck
from app.schemas.schemas import DeviceInfoIn, RiskResultOut
from app.deps import get_current_user

router = APIRouter()


def calculate_risk(prev: Device | None, cur: DeviceInfoIn) -> tuple[int, dict]:
    score = 0
    details = {}
    if prev:
        if prev.sim_info != cur.sim_info:
            score += 40
            details["sim_change"] = True
        if prev.ip_address != cur.ip_address:
            score += 20
            details["ip_change"] = True
        if prev.os_info != cur.os_info:
            score += 10
            details["os_change"] = True
    else:
        score += 10  # new device baseline
        details["new_device"] = True
    details["score_components"] = score
    return score, details


@router.post("/check", response_model=RiskResultOut)
def system_check(payload: DeviceInfoIn, db: Session = Depends(get_db), user=Depends(get_current_user)):
    prev = (
        db.query(Device)
        .filter(Device.user_id == user.id, Device.device_id == payload.device_id)
        .first()
    )
    score, details = calculate_risk(prev, payload)

    if prev:
        prev.os_info = payload.os_info
        prev.sim_info = payload.sim_info
        prev.ip_address = payload.ip_address
        prev.last_seen = datetime.utcnow()
    else:
        dev = Device(
            user_id=user.id,
            device_id=payload.device_id,
            os_info=payload.os_info,
            sim_info=payload.sim_info,
            ip_address=payload.ip_address,
        )
        db.add(dev)

    db.add(SystemCheck(user_id=user.id, check_type="device_ip_sim", result=str(details), score=score))
    db.commit()
    return RiskResultOut(score=score, details=details)

