# app/schemas/pet.py
import uuid
from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel

PetStatus = str  # 'available' | 'reserved' | 'sold'

class PetCreate(BaseModel):
    name: str
    species: str
    breed: str | None = None
    age: int | None = None
    price: Decimal
    owner_id: uuid.UUID | None = None

class PetUpdate(BaseModel):
    name: str | None = None
    species: str | None = None
    breed: str | None = None
    age: int | None = None
    price: Decimal | None = None
    status: PetStatus | None = None
    owner_id: uuid.UUID | None = None

class PetOut(BaseModel):
    id: uuid.UUID
    name: str
    species: str
    breed: str | None
    age: int | None
    price: Decimal
    status: str
    owner_id: uuid.UUID | None
    created_at: datetime
    model_config = {"from_attributes": True}