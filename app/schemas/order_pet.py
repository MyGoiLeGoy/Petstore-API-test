# app/schemas/order_pet.py
import uuid
from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel

OrderStatus = str  # 'pending' | 'paid' | 'cancelled'

class OrderPetCreate(BaseModel):
    customer_id: uuid.UUID
    pet_id: uuid.UUID
    total_amount: Decimal

class OrderPetUpdate(BaseModel):
    status: OrderStatus

class OrderPetOut(BaseModel):
    id: uuid.UUID
    customer_id: uuid.UUID
    pet_id: uuid.UUID
    total_amount: Decimal
    status: str
    order_date: datetime
    model_config = {"from_attributes": True}