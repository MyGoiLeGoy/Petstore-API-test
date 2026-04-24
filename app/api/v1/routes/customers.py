import uuid

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.api.v1.deps import get_db
from app.repositories.customer_repository import CustomerRepository
from app.schemas.customer import CustomerCreate, CustomerOut, CustomerUpdate
from app.services.customer_service import CustomerService

router = APIRouter(prefix='/customers', tags=['customers'])

def get_service(db: AsyncSession = Depends(get_db)) -> CustomerService:
    return CustomerService(CustomerRepository(db))

@router.get('/', response_model=list[CustomerOut])
async def list_customers(skip: int=0, limit=100, service: CustomerService = Depends(get_service)):
    return await service.get_all_customers(skip, limit)

@router.post('/', response_model=CustomerOut, status_code=201)
async def create_customer(data: CustomerCreate, service: CustomerService = Depends(get_service)):
    return await service.create_customer(data)

@router.get('/{customer_id}', response_model=CustomerOut)
async def get_customer_by_id(customer_id: uuid.UUID, service: CustomerService = Depends(get_service)):
    return await service.get_customer(customer_id=customer_id)

@router.patch('/{customer_id}', response_model=CustomerOut)
async def update_customer(customer_id: uuid.UUID, data: CustomerUpdate,
                          service: CustomerService = Depends(get_service)):
    return await service.update_customer(customer_id, data)
 
@router.delete('/{customer_id}', status_code=204)
async def delete_customer(customer_id: uuid.UUID,
                          service: CustomerService = Depends(get_service)):
    await service.delete_customer(customer_id)
