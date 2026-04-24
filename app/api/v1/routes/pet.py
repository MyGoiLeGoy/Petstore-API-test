import uuid
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.api.v1.deps import get_db
from app.repositories.pet_repository import PetRepository
from app.services.pet_service import PetService
from app.schemas.pet import PetCreate, PetUpdate, PetOut
 
router = APIRouter(prefix='/pets', tags=['pets'])
 
def get_service(db: AsyncSession = Depends(get_db)) -> PetService:
    return PetService(PetRepository(db))
 
@router.get('/', response_model=list[PetOut])
async def list_pets(skip: int = 0, limit: int = 100,
                    pet_status: str | None = None,
                    service: PetService = Depends(get_service)):
    return await service.list_pets(skip=skip, limit=limit, pet_status=pet_status)
 
@router.post('/', response_model=PetOut, status_code=201)
async def create_pet(data: PetCreate,
                     service: PetService = Depends(get_service)):
    return await service.create_pet(data)
 
@router.get('/{pet_id}', response_model=PetOut)
async def get_pet(pet_id: uuid.UUID,
                  service: PetService = Depends(get_service)):
    return await service.get_pet(pet_id)

@router.get('/name/{pet_name}', response_model=list[PetOut])
async def get_pet_by_name(pet_name: str, skip: int = 0, limit: int = 100,
                  service: PetService = Depends(get_service)):
    return await service.get_pet_by_name(pet_name, skip, limit)
 
@router.patch('/{pet_id}', response_model=PetOut)
async def update_pet(pet_id: uuid.UUID, data: PetUpdate,
                     service: PetService = Depends(get_service)):
    return await service.update_pet(pet_id, data)
 
@router.delete('/{pet_id}', status_code=204)
async def delete_pet(pet_id: uuid.UUID,
                     service: PetService = Depends(get_service)):
    await service.delete_pet(pet_id)
