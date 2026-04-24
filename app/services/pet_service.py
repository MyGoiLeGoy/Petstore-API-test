import uuid

from fastapi import HTTPException, status

from app.repositories.pet_repository import PetRepository
from app.schemas.pet import PetCreate, PetOut, PetUpdate

VALID_STATUSES = { 'available', 'reserved', 'sold' }

class PetService:
    def __init__(self, repository: PetRepository):
        self.repository = repository
    
    async def list_pets(self, skip: int = 0, limit: int = 100, pet_status: str | None = None) -> PetOut:
        if pet_status and pet_status not in VALID_STATUSES:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Invalid status: {pet_status}. Acceptable values: {VALID_STATUSES}")
        
        results = await self.repository.get_all(skip, limit, pet_status)
        return [PetOut.model_validate(result) for result in results]
    
    async def get_pet(self, pet_id: uuid.UUID) -> PetOut:
        pet = await self.repository.get_by_id(pet_id=pet_id)
        if not pet:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"No pet was found with id: {pet_id}.")
        
        return PetOut.model_validate(pet)
    
    async def get_pet_by_name(self, name: str, skip: int = 0, limit: int = 0) -> list[PetOut]:
        pets = await self.repository.get_by_name(name=name, skip=skip, limit=limit)
        return [PetOut.model_validate(pet) for pet in pets]

    async def create_pet(self, data: PetCreate) -> PetOut:
        pet = await self.repository.create(
            name=data.name, species=data.species, breed=data.breed,
            price=data.price, age=data.age, owner_id=data.owner_id
        )

        return PetOut.model_validate(pet)
    
    async def update_pet(self, pet_id: uuid.UUID, data: PetUpdate) -> PetOut:
        existing = self.repository.get_by_id(pet_id)
        if not existing:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, details=f"No pet found for {pet_id}")
        
        pet = await self.repository.update(existing, **data.model_dump(exclude_none=True))
        return PetOut.model_validate(pet)

    async def delete_pet(self, pet_id: uuid.UUID) -> None:
        existing = self.repository.get_by_id(pet_id=pet_id)
        if not existing:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, details=f"No pet found for {pet_id}.")
        
        await self.repository.delete(existing)
