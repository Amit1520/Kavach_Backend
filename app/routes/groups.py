from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.models import Group, GroupMember
from app.schemas.schemas import GroupCreateIn, GroupAddMemberIn
from app.deps import get_current_user

router = APIRouter()


@router.post("/create")
def create_group(payload: GroupCreateIn, db: Session = Depends(get_db), user=Depends(get_current_user)):
    group = Group(name=payload.name, created_by=user.id)
    db.add(group)
    db.flush()
    db.add(GroupMember(group_id=group.id, user_id=user.id, role="admin"))
    db.commit()
    return {"group_id": group.id, "name": group.name}


@router.post("/add-member")
def add_member(payload: GroupAddMemberIn, db: Session = Depends(get_db), user=Depends(get_current_user)):
    gm = db.query(GroupMember).filter(GroupMember.group_id == payload.group_id, GroupMember.user_id == user.id).first()
    if not gm or gm.role != "admin":
        raise HTTPException(status_code=403, detail="Only admins can add members")

    if db.query(GroupMember).filter(GroupMember.group_id == payload.group_id, GroupMember.user_id == payload.user_id).first():
        return {"status": "exists"}

    db.add(GroupMember(group_id=payload.group_id, user_id=payload.user_id, role=payload.role or "member"))
    db.commit()
    return {"status": "added"}

