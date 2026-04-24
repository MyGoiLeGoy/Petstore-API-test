# app/schemas/customer.py
import uuid
from datetime import datetime
from pydantic import BaseModel, EmailStr

class CustomerCreate(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    phone: str | None = None

class CustomerUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    email: EmailStr | None = None
    phone: str | None = None

class CustomerOut(BaseModel):
    id: uuid.UUID
    first_name: str
    last_name: str
    email: str
    phone: str | None
    created_at: datetime
    model_config = {"from_attributes": True}