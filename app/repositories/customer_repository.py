import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.models import Customer

class CustomerRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, customer_id: uuid.UUID) -> Customer | None:
        result = await self.session.execute(
            select(Customer).where(Customer.id == customer_id)
        )
        return result.scalar_one_or_none()
    
    async def get_by_email(self, email: str) -> Customer | None:
        result = await self.session.execute(
            select(Customer).where(Customer.email == email)
        )
        return result.scalar_one_or_none()
    
    async def get_all(self, skip: int = 0, limit: int = 100) -> list[Customer]:
        result = await self.session.execute(
            select(Customer).offset(skip).limit(limit)
        )
        return list(result.scalars().all())
    
    async def create(self, first_name: str, last_name: str, email: str, phone: str | None) -> Customer:
        customer = Customer(
            first_name = first_name,
            last_name = last_name,
            email = email,
            phone = phone
        )

        self.session.add(customer)
        await self.session.commit()
        await self.session.refresh(customer)
        return customer

    async def update(self, customer: Customer, **kwargs) -> Customer:
        for key, value in kwargs.items():
            setattr(customer, key, value)
        
        await self.session.commit()
        await self.session.refresh(customer)
        return customer
    
    async def delete(self, customer: Customer) -> None:
        await self.session.delete(customer)
        await self.session.commit()