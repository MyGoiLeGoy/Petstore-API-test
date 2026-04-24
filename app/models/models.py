from typing import Optional
import datetime
import decimal
import uuid

from sqlalchemy import CheckConstraint, DateTime, ForeignKeyConstraint, Integer, Numeric, PrimaryKeyConstraint, String, UniqueConstraint, Uuid, text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

class Base(DeclarativeBase):
    pass


class Customer(Base):
    __tablename__ = 'customer'
    __table_args__ = (
        PrimaryKeyConstraint('id', name='customer_pkey'),
        UniqueConstraint('email', name='customer_email_key')
    )

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, server_default=text('gen_random_uuid()'))
    first_name: Mapped[str] = mapped_column(String(100), nullable=False)
    last_name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(255), nullable=False)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, nullable=False, server_default=text('now()'))
    phone: Mapped[Optional[str]] = mapped_column(String(30))

    pet: Mapped[list['Pet']] = relationship('Pet', back_populates='owner')
    order_pet: Mapped[list['OrderPet']] = relationship('OrderPet', back_populates='customer')


class Pet(Base):
    __tablename__ = 'pet'
    __table_args__ = (
        CheckConstraint('age >= 0', name='pet_age_check'),
        CheckConstraint('price >= 0::numeric', name='pet_price_check'),
        CheckConstraint("status::text = ANY (ARRAY['available'::character varying, 'reserved'::character varying, 'sold'::character varying]::text[])", name='pet_status_check'),
        ForeignKeyConstraint(['owner_id'], ['customer.id'], ondelete='SET NULL', name='fk_pet_owner'),
        PrimaryKeyConstraint('id', name='pet_pkey')
    )

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, server_default=text('gen_random_uuid()'))
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    species: Mapped[str] = mapped_column(String(50), nullable=False)
    price: Mapped[decimal.Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    status: Mapped[str] = mapped_column(String(30), nullable=False, server_default=text("'available'::character varying"))
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime, nullable=False, server_default=text('now()'))
    breed: Mapped[Optional[str]] = mapped_column(String(100))
    age: Mapped[Optional[int]] = mapped_column(Integer)
    owner_id: Mapped[Optional[uuid.UUID]] = mapped_column(Uuid)

    owner: Mapped[Optional['Customer']] = relationship('Customer', back_populates='pet')
    order_pet: Mapped['OrderPet'] = relationship('OrderPet', uselist=False, back_populates='pet')


class OrderPet(Base):
    __tablename__ = 'order_pet'
    __table_args__ = (
        CheckConstraint("status::text = ANY (ARRAY['pending'::character varying, 'paid'::character varying, 'cancelled'::character varying]::text[])", name='order_pet_status_check'),
        CheckConstraint('total_amount >= 0::numeric', name='order_pet_total_amount_check'),
        ForeignKeyConstraint(['customer_id'], ['customer.id'], ondelete='CASCADE', name='fk_order_customer'),
        ForeignKeyConstraint(['pet_id'], ['pet.id'], ondelete='RESTRICT', name='fk_order_pet'),
        PrimaryKeyConstraint('id', name='order_pet_pkey'),
        UniqueConstraint('pet_id', name='order_pet_pet_id_key')
    )

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, server_default=text('gen_random_uuid()'))
    customer_id: Mapped[uuid.UUID] = mapped_column(Uuid, nullable=False)
    pet_id: Mapped[uuid.UUID] = mapped_column(Uuid, nullable=False)
    order_date: Mapped[datetime.datetime] = mapped_column(DateTime, nullable=False, server_default=text('now()'))
    total_amount: Mapped[decimal.Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    status: Mapped[str] = mapped_column(String(30), nullable=False, server_default=text("'pending'::character varying"))

    customer: Mapped['Customer'] = relationship('Customer', back_populates='order_pet')
    pet: Mapped['Pet'] = relationship('Pet', back_populates='order_pet')
