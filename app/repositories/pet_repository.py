from decimal import Decimal
import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.models import Pet

class PetRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, pet_id: uuid.UUID) -> Pet | None:
        result = await self.session.execute(
            select(Pet).where(Pet.id == pet_id)
        )

        return result.scalar_one_or_none()
    
    async def get_by_name(self, name: str, skip: int = 0, limit: int = 100) -> list[Pet]:
        result = await self.session.execute(
            select(Pet).where(Pet.name == name).offset(skip).limit(limit)
        )

        return list(result.scalars().all())
    
    async def get_all(self, skip: int = 0, limit: int = 100, status: str | None = None) -> list[Pet]:
        query = select(Pet)

        if status:
            query = query.where(Pet.status == status)
        result = await self.session.execute(query.offset(skip).limit(limit))
        return list(result.scalars().all())


    async def create(self, name: str, species: str, price: Decimal,
                     breed: str | None = None, age: int | None = None,
                     owner_id: uuid.UUID | None = None) -> Pet:
        pet = Pet(
            name = name, 
            species = species, 
            price = price,
            breed = breed, 
            age = age,
            owner_id = owner_id)
        
        self.session.add(pet)
        await self.session.commit()
        await self.session.refresh(Pet)
        return pet
    
    async def update(self, pet: Pet, **kwargs) -> Pet:
        for key, value in kwargs:
            setattr(pet, key, value)
        
        await self.session.commit()
        await self.session.refresh(Pet)
        return pet
    
    async def delete(self, pet: Pet) -> None:
        await self.session.delete(pet)
        await self.session.commit()

        
