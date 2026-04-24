import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.models import OrderPet
from sqlalchemy import select

class OrderPetRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, order_id: uuid.UUID) -> OrderPet | None:
        result = await self.session.execute(
            select(OrderPet).where(OrderPet.id == order_id)
        )
        return result.scalar_one_or_none()

    async def get_by_customer(self, customer_id: uuid.UUID) -> list[OrderPet] | None:
        result = await self.session.execute(
            select(OrderPet).where(OrderPet.customer_id == customer_id)
        )

        return list(result.scalars().all())
    
    async def create(self, customer_id: uuid.UUID,
                     pet_id: uuid.UUID, total_amount) -> OrderPet:
        order_pet = OrderPet(
            customer_id = customer_id,
            pet_id = pet_id,
            total_amount = total_amount
        )

        self.session.add(order_pet)
        await self.session.commit()
        await self.session.refresh(OrderPet)
        return order_pet
    
    async def update(self, order: OrderPet, **kwargs) -> OrderPet:
        for key, value in kwargs:
            setattr(order, key, value)
        
        await self.session.commit()
        await self.session.refresh(OrderPet)
        return order
    

