from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import List, Optional

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class ResumeBase(BaseModel):
    filename: str
    filepath: str
    upload_time: Optional[datetime] = None

class ResumeCreate(ResumeBase):
    user_id: int

class ResumeOut(BaseModel):
    id: int
    filename: str
    filepath: str
    user_id: int
    upload_time: datetime

    model_config = {
        "from_attributes": True
    }