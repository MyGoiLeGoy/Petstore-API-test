import uuid
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.api.v1.deps import get_db
from app.repositories.order_pet_repository import OrderPetRepository
from app.repositories.pet_repository import PetRepository
from app.services.order_pet_service import OrderPetService
from app.schemas.order_pet import OrderPetCreate, OrderPetUpdate, OrderPetOut
 
router = APIRouter(prefix='/orders', tags=['orders'])
 
def get_service(db: AsyncSession = Depends(get_db)) -> OrderPetService:
    return OrderPetService(OrderPetRepository(db), PetRepository(db))
 
@router.post('/', response_model=OrderPetOut, status_code=201)
async def create_order(data: OrderPetCreate,
                       service: OrderPetService = Depends(get_service)):
    return await service.create_order(data)
 
@router.patch('/{order_id}', response_model=OrderPetOut)
async def update_order_status(order_id: uuid.UUID, data: OrderPetUpdate,
                              service: OrderPetService = Depends(get_service)):
    return await service.update_order_status(order_id, data)
 
@router.get('/customer/{customer_id}', response_model=list[OrderPetOut])
async def get_orders_by_customer(
        customer_id: uuid.UUID,
        service: OrderPetService = Depends(get_service)):
    return await service.get_orders_by_customer(customer_id)
