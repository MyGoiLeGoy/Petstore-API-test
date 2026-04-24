import uuid
from fastapi import HTTPException, status

from app.repositories.customer_repository import CustomerRepository
from app.repositories.order_pet_repository import OrderPetRepository
from app.repositories.pet_repository import PetRepository
from app.schemas.order_pet import OrderPetCreate, OrderPetOut, OrderPetUpdate

VALID_STATUSES = {'pending', 'paid', 'cancelled'}

class OrderPetService:
    def __init__(self, repository: OrderPetRepository, 
                 pet_repository: PetRepository, 
                 customer_repository: CustomerRepository,
                 order_repository: OrderPetRepository):
        self.repository = repository
        self.pet_repository = pet_repository
        self.customer_repository = customer_repository
        self.order_repository = order_repository

    async def create_order_pet(self, data: OrderPetCreate) -> OrderPetOut:
        pet = await self.pet_repository.get_by_id(pet_id=data.pet_id)

        if not pet:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, details=f"No pet found for {data.pet_id}")
        
        customer = await self.customer_repository.get_by_id(customer_id=data.customer_id)

        if not customer:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, details=f"No pet found for {data.customer_id}")

        order_pet = await self.repository.create(customer_id=data.customer_id, pet_id = data.pet_id, total_amount=data.price)
        await self.pet_repository.update(pet, status='reserved')
        return OrderPetCreate.model_validate(order_pet)

    async def update_order_status(self, order_id: uuid.UUID,
                                  data: OrderPetUpdate) -> OrderPetOut:
        if data.status not in VALID_STATUSES:
            raise HTTPException(status_code=400,
                detail=f'Status invalide. Valeurs : {VALID_STATUSES}')
        order = await self.order_repository.get_by_id(order_id)
        if not order:
            raise HTTPException(status_code=404,
                                detail=f'Order {order_id} not found')
 
        pet = await self.pet_repository.get_by_id(order.pet_id)
        if pet:
            if data.status == 'paid':
                await self.pet_repository.update(pet, status='sold')
            elif data.status == 'cancelled':
                await self.pet_repository.update(pet, status='available')
 
        order = await self.order_repository.update_status(order, data.status)
        return OrderPetOut.model_validate(order)
 
    async def get_orders_by_customer(self, customer_id: uuid.UUID) -> list[OrderPetOut]:
        orders = await self.order_repository.get_by_customer(customer_id)
        return [OrderPetOut.model_validate(o) for o in orders]
