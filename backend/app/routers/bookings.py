# backend/app/routers/bookings.py
# ЗАМЕНИ ФАЙЛ ПОЛНОСТЬЮ

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime

from ..database import get_db
from ..models import User, Flight, Booking
from ..schemas import BookingCreateRequest

router = APIRouter(prefix="/bookings", tags=["Bookings"])

ALLOWED_PAYMENT_METHODS = [
    "Kaspi",
    "Halyk Bank",
    "Freedom Bank",
    "Visa / Mastercard",
    "Наличные в офисе",
]


def build_booking_response(booking: Booking):
    return {
        "id": booking.id,
        "order_number": booking.order_number,
        "status": booking.status,
        "total_price": booking.total_price,
        "passenger_full_name": booking.passenger_full_name,
        "passenger_iin": booking.passenger_iin,
        "document_type": booking.document_type,
        "document_number": booking.document_number,
        "payment_method": booking.payment_method,
        "created_at": booking.created_at.isoformat(),
        "flight": {
            "id": booking.flight.id,
            "airline": booking.flight.airline,
            "flight_number": booking.flight.flight_number,
            "origin": booking.flight.origin,
            "destination": booking.flight.destination,
            "departure_date": booking.flight.departure_date,
            "departure_time": booking.flight.departure_time,
            "arrival_time": booking.flight.arrival_time,
            "duration": booking.flight.duration,
            "stops": booking.flight.stops,
            "baggage": booking.flight.baggage,
            "price": booking.flight.price,
            "seats_left": booking.flight.seats_left,
        },
    }


@router.get("/user/{user_id}")
def get_user_bookings(user_id: int, db: Session = Depends(get_db)):
    bookings = (
        db.query(Booking)
        .filter(Booking.user_id == user_id)
        .order_by(Booking.id.desc())
        .all()
    )
    return [build_booking_response(b) for b in bookings]


@router.post("")
def create_booking(payload: BookingCreateRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == payload.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Пользователь не найден")

    flight = db.query(Flight).filter(Flight.id == payload.flight_id).first()
    if not flight:
        raise HTTPException(status_code=404, detail="Рейс не найден")

    if flight.seats_left <= 0:
        raise HTTPException(status_code=400, detail="Свободных мест нет")

    payment_method = payload.payment_method.strip()

    if payment_method not in ALLOWED_PAYMENT_METHODS:
        raise HTTPException(status_code=400, detail="Некорректный способ оплаты")

    order_number = f"FG-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}-{user.id}"

    booking = Booking(
        user_id=user.id,
        flight_id=flight.id,
        passenger_full_name=payload.passenger_full_name.strip(),
        passenger_iin=payload.passenger_iin.strip() if payload.passenger_iin else None,
        document_type=payload.document_type.strip() if payload.document_type else None,
        document_number=payload.document_number.strip() if payload.document_number else None,
        payment_method=payment_method,
        total_price=flight.price,
        status="Оформлен",
        order_number=order_number,
    )

    flight.seats_left -= 1

    db.add(booking)
    db.commit()
    db.refresh(booking)

    return {
        "success": True,
        "message": "Бронирование успешно создано",
        "booking": build_booking_response(booking),
    }


@router.post("/{booking_id}/cancel")
def cancel_booking(booking_id: int, db: Session = Depends(get_db)):
    booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Бронирование не найдено")

    if booking.status == "Отменён":
        raise HTTPException(status_code=400, detail="Бронирование уже отменено")

    flight = db.query(Flight).filter(Flight.id == booking.flight_id).first()
    if not flight:
        raise HTTPException(status_code=404, detail="Рейс не найден")

    booking.status = "Отменён"
    flight.seats_left += 1

    db.commit()
    db.refresh(booking)

    return {
        "success": True,
        "message": "Бронирование отменено",
        "booking": build_booking_response(booking),
    }