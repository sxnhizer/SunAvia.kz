# backend/app/models.py

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Float, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)

    iin = Column(String, nullable=True)
    document_type = Column(String, nullable=True)

    id_card_number = Column(String, nullable=True)
    id_card_issued_by = Column(String, nullable=True)
    id_card_expiry_date = Column(String, nullable=True)

    passport_number = Column(String, nullable=True)
    passport_expiry_date = Column(String, nullable=True)
    last_name_en = Column(String, nullable=True)
    first_name_en = Column(String, nullable=True)

    default_payment_method = Column(String, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)

    bookings = relationship("Booking", back_populates="user", cascade="all, delete-orphan")


class Flight(Base):
    __tablename__ = "flights"

    id = Column(Integer, primary_key=True, index=True)
    airline = Column(String, nullable=False)
    flight_number = Column(String, nullable=False)

    origin = Column(String, nullable=False)
    destination = Column(String, nullable=False)

    departure_date = Column(String, nullable=False)
    departure_time = Column(String, nullable=False)
    arrival_time = Column(String, nullable=False)

    duration = Column(String, nullable=False)
    stops = Column(Integer, default=0)

    baggage = Column(String, nullable=True)
    hand_luggage = Column(String, nullable=True)
    baggage_included = Column(Boolean, default=False)

    fare_name = Column(String, nullable=True)
    cabin_class = Column(String, nullable=True)  # Economy / Business / Comfort / First
    included_services = Column(String, nullable=True)
    meal = Column(String, nullable=True)

    refundable = Column(Boolean, default=False)
    exchangeable = Column(Boolean, default=False)
    animals_allowed = Column(Boolean, default=False)
    seat_selection = Column(Boolean, default=False)
    wifi = Column(Boolean, default=False)
    entertainment = Column(Boolean, default=False)

    is_discount = Column(Boolean, default=False)
    old_price = Column(Float, nullable=True)

    price = Column(Float, nullable=False)
    seats_left = Column(Integer, default=9)
    load_percent = Column(Integer, default=0)

    created_at = Column(DateTime, default=datetime.utcnow)

    bookings = relationship("Booking", back_populates="flight", cascade="all, delete-orphan")


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    flight_id = Column(Integer, ForeignKey("flights.id"), nullable=False)

    passenger_full_name = Column(String, nullable=False)
    passenger_iin = Column(String, nullable=True)
    document_type = Column(String, nullable=True)
    document_number = Column(String, nullable=True)

    payment_method = Column(String, nullable=True)

    total_price = Column(Float, nullable=False)
    status = Column(String, default="Оформлен")
    order_number = Column(String, unique=True, index=True, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="bookings")
    flight = relationship("Flight", back_populates="bookings")