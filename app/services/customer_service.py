import uuid

from fastapi import HTTPException, status

from app.models.models import Customer
from app.repositories.customer_repository import CustomerRepository
from app.schemas.customer import CustomerCreate, CustomerOut, CustomerUpdate


class CustomerService:
    def __init__(self, repository: CustomerRepository):
        self.repository = repository
    
    async def get_all_customers(self, skip: int = 0, limit: int = 100) -> list[CustomerOut]:
        result = await self.repository.get_all(skip=skip, limit=limit)
        return [CustomerOut.model_validate(c) for c in result]

    async def get_customer(self, customer_id: uuid.UUID) -> CustomerOut:
        result = await self.repository.get_by_id(customer_id=customer_id)

        if not result:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Customer {customer_id} not found.')

        return CustomerOut.model_validate(result)
    
    async def create_customer(self, data: CustomerCreate) -> CustomerOut:
        existing = await self.repository.get_by_email(data.email)

        if existing:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f'Customer {data.email} already exists.')

        new_customer = CustomerCreate(
            first_name = data.first_name,
            last_name = data.last_name,
            email = data.email,
            phone = data.phone
        )

        await self.repository.create(data.first_name, data.last_name, data.email, data.phone)
        return CustomerOut.model_validate(new_customer)
    
    async def update_customer(self, customer_id: uuid.UUID, data: CustomerUpdate) -> CustomerOut:
        customer = await self.repository.get_by_id(customer_id=customer_id)

        if not customer:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Customer {customer_id} doesn't exist.")
        
        customer = await self.repository.update(customer, **data.model_dump(exclude_none=True))

        return CustomerOut.model_validate(customer)
    
    async def delete_customer(self, customer_id: uuid.UUID) -> None:
        customer = await self.repository.get_by_id(customer_id=customer_id)

        if not customer:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Customer {customer_id} doesn't exist.")
        
        await self.repository.delete(customer)