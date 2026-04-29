# backend/app/schemas.py

from pydantic import BaseModel, EmailStr
from typing import Optional


class RegisterRequest(BaseModel):
    full_name: str
    email: EmailStr
    password: str


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class AuthResponse(BaseModel):
    success: bool
    message: str
    access_token: str
    token_type: str
    user: dict


class UpdateEmailRequest(BaseModel):
    user_id: int
    new_email: EmailStr


class UpdatePasswordRequest(BaseModel):
    user_id: int
    old_password: str
    new_password: str


class UpdatePaymentMethodRequest(BaseModel):
    user_id: int
    default_payment_method: str


class UpdatePassengerDocumentRequest(BaseModel):
    user_id: int
    iin: Optional[str] = None
    document_type: Optional[str] = None

    id_card_number: Optional[str] = None
    id_card_issued_by: Optional[str] = None
    id_card_expiry_date: Optional[str] = None

    passport_number: Optional[str] = None
    passport_expiry_date: Optional[str] = None
    last_name_en: Optional[str] = None
    first_name_en: Optional[str] = None


class FlightCreateRequest(BaseModel):
    airline: str
    flight_number: str
    origin: str
    destination: str
    departure_date: str
    departure_time: str
    arrival_time: str
    duration: str
    stops: int = 0

    baggage: Optional[str] = None
    hand_luggage: Optional[str] = None
    baggage_included: bool = False

    fare_name: Optional[str] = None
    cabin_class: Optional[str] = None
    included_services: Optional[str] = None
    meal: Optional[str] = None

    refundable: bool = False
    exchangeable: bool = False
    animals_allowed: bool = False
    seat_selection: bool = False
    wifi: bool = False
    entertainment: bool = False

    is_discount: bool = False
    old_price: Optional[float] = None

    price: float
    seats_left: int = 9
    load_percent: int = 0


class BookingCreateRequest(BaseModel):
    user_id: int
    flight_id: int
    passenger_full_name: str
    passenger_iin: Optional[str] = None
    document_type: Optional[str] = None
    document_number: Optional[str] = None
    payment_method: str