from datetime import datetime
from typing import Optional, List, Any
from pydantic import BaseModel, EmailStr


class TokenPair(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class UserCreate(BaseModel):
    username: str
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    password: str
    identity_key: str
    signed_prekey: str
    one_time_prekeys: List[Any]


class UserOut(BaseModel):
    id: int
    username: str
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class LoginIn(BaseModel):
    username: str
    password: str


class KeyBundleOut(BaseModel):
    identity_key: str
    signed_prekey: str
    one_time_prekeys: List[Any]


class MessageIn(BaseModel):
    receiver_id: Optional[int] = None
    group_id: Optional[int] = None
    ciphertext: str
    media_url: Optional[str] = None


class MessageOut(BaseModel):
    id: int
    sender_id: int
    receiver_id: Optional[int]
    group_id: Optional[int]
    ciphertext: str
    media_url: Optional[str]
    status: str
    timestamp: datetime

    class Config:
        from_attributes = True


class GroupCreateIn(BaseModel):
    name: str


class GroupAddMemberIn(BaseModel):
    group_id: int
    user_id: int
    role: Optional[str] = "member"


class DeviceInfoIn(BaseModel):
    device_id: str
    os_info: Optional[str] = None
    sim_info: Optional[str] = None
    ip_address: Optional[str] = None


class RiskResultOut(BaseModel):
    score: int
    details: dict

