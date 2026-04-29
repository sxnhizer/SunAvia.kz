# backend/app/routers/flights.py
# ПОЛНОСТЬЮ ЗАМЕНИ НА ЭТО

from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import asc, desc

from ..database import get_db
from ..models import Flight
from ..schemas import FlightCreateRequest

router = APIRouter(prefix="/flights", tags=["Flights"])


def build_flight_response(flight: Flight):
    return {
        "id": flight.id,
        "airline": flight.airline,
        "flight_number": flight.flight_number,
        "origin": flight.origin,
        "destination": flight.destination,
        "departure_date": flight.departure_date,
        "departure_time": flight.departure_time,
        "arrival_time": flight.arrival_time,
        "duration": flight.duration,
        "stops": flight.stops,
        "baggage": flight.baggage,
        "hand_luggage": getattr(flight, "hand_luggage", None),
        "baggage_included": getattr(flight, "baggage_included", False),
        "fare_name": getattr(flight, "fare_name", None),
        "cabin_class": getattr(flight, "cabin_class", None),
        "included_services": getattr(flight, "included_services", None),
        "meal": getattr(flight, "meal", None),
        "refundable": getattr(flight, "refundable", False),
        "exchangeable": getattr(flight, "exchangeable", False),
        "animals_allowed": getattr(flight, "animals_allowed", False),
        "seat_selection": getattr(flight, "seat_selection", False),
        "wifi": getattr(flight, "wifi", False),
        "entertainment": getattr(flight, "entertainment", False),
        "is_discount": getattr(flight, "is_discount", False),
        "old_price": getattr(flight, "old_price", None),
        "price": flight.price,
        "seats_left": flight.seats_left,
        "load_percent": getattr(flight, "load_percent", 0),
    }


@router.get("")
def get_flights(
    origin: Optional[str] = Query(None),
    destination: Optional[str] = Query(None),
    departure_date: Optional[str] = Query(None),
    return_date: Optional[str] = Query(None),
    airline: Optional[str] = Query(None),
    cabin_class: Optional[str] = Query(None),
    min_price: Optional[float] = Query(None),
    max_price: Optional[float] = Query(None),
    baggage_included: Optional[bool] = Query(None),
    is_discount: Optional[bool] = Query(None),
    direct_only: Optional[bool] = Query(None),
    refundable: Optional[bool] = Query(None),
    meal_included: Optional[bool] = Query(None),
    animals_allowed: Optional[bool] = Query(None),
    passengers: Optional[int] = Query(1),
    sort_by: Optional[str] = Query("newest"),
    db: Session = Depends(get_db),
):
    query = db.query(Flight)

    if origin:
        query = query.filter(Flight.origin.ilike(f"%{origin.strip()}%"))

    if destination:
        query = query.filter(Flight.destination.ilike(f"%{destination.strip()}%"))

    if departure_date:
        query = query.filter(Flight.departure_date == departure_date.strip())

    if airline:
        query = query.filter(Flight.airline == airline.strip())

    if hasattr(Flight, "cabin_class") and cabin_class:
        query = query.filter(Flight.cabin_class == cabin_class.strip())

    if min_price is not None:
        query = query.filter(Flight.price >= min_price)

    if max_price is not None:
        query = query.filter(Flight.price <= max_price)

    if hasattr(Flight, "baggage_included") and baggage_included is not None:
        query = query.filter(Flight.baggage_included == baggage_included)

    if hasattr(Flight, "is_discount") and is_discount is not None:
        query = query.filter(Flight.is_discount == is_discount)

    if direct_only:
        query = query.filter(Flight.stops == 0)

    if hasattr(Flight, "refundable") and refundable is not None:
        query = query.filter(Flight.refundable == refundable)

    if hasattr(Flight, "meal") and meal_included:
        query = query.filter(Flight.meal.isnot(None)).filter(Flight.meal != "Нет")

    if hasattr(Flight, "animals_allowed") and animals_allowed is not None:
        query = query.filter(Flight.animals_allowed == animals_allowed)

    if passengers is not None and passengers > 0:
        query = query.filter(Flight.seats_left >= passengers)

    if sort_by == "price_asc":
        query = query.order_by(asc(Flight.price))
    elif sort_by == "price_desc":
        query = query.order_by(desc(Flight.price))
    elif sort_by == "departure_asc":
        query = query.order_by(asc(Flight.departure_date), asc(Flight.departure_time))
    elif sort_by == "load_desc" and hasattr(Flight, "load_percent"):
        query = query.order_by(desc(Flight.load_percent))
    else:
        query = query.order_by(desc(Flight.id))

    flights = query.all()
    return [build_flight_response(f) for f in flights]


@router.get("/meta")
def get_flights_meta(db: Session = Depends(get_db)):
    flights = db.query(Flight).all()

    origins = sorted(list({f.origin for f in flights if f.origin}))
    destinations = sorted(list({f.destination for f in flights if f.destination}))
    airlines = sorted(list({f.airline for f in flights if f.airline}))
    cabin_classes = sorted(
        list({getattr(f, "cabin_class", None) for f in flights if getattr(f, "cabin_class", None)})
    )

    popular_routes_raw = {}
    for f in flights:
        key = f"{f.origin} → {f.destination}"
        if key not in popular_routes_raw or f.price < popular_routes_raw[key]["price"]:
            popular_routes_raw[key] = {
                "origin": f.origin,
                "destination": f.destination,
                "price": f.price,
                "airline": f.airline,
            }

    popular_routes = sorted(
        list(popular_routes_raw.values()),
        key=lambda x: x["price"]
    )[:8]

    return {
        "origins": origins,
        "destinations": destinations,
        "airlines": airlines,
        "cabin_classes": cabin_classes,
        "popular_routes": popular_routes,
    }


@router.get("/{flight_id}")
def get_flight(flight_id: int, db: Session = Depends(get_db)):
    flight = db.query(Flight).filter(Flight.id == flight_id).first()
    if not flight:
        raise HTTPException(status_code=404, detail="Рейс не найден")
    return build_flight_response(flight)


@router.post("")
def create_flight(payload: FlightCreateRequest, db: Session = Depends(get_db)):
    flight = Flight(
        airline=payload.airline,
        flight_number=payload.flight_number,
        origin=payload.origin,
        destination=payload.destination,
        departure_date=payload.departure_date,
        departure_time=payload.departure_time,
        arrival_time=payload.arrival_time,
        duration=payload.duration,
        stops=payload.stops,
        baggage=payload.baggage,
        hand_luggage=getattr(payload, "hand_luggage", None),
        baggage_included=getattr(payload, "baggage_included", False),
        fare_name=getattr(payload, "fare_name", None),
        cabin_class=getattr(payload, "cabin_class", None),
        included_services=getattr(payload, "included_services", None),
        meal=getattr(payload, "meal", None),
        refundable=getattr(payload, "refundable", False),
        exchangeable=getattr(payload, "exchangeable", False),
        animals_allowed=getattr(payload, "animals_allowed", False),
        seat_selection=getattr(payload, "seat_selection", False),
        wifi=getattr(payload, "wifi", False),
        entertainment=getattr(payload, "entertainment", False),
        is_discount=getattr(payload, "is_discount", False),
        old_price=getattr(payload, "old_price", None),
        price=payload.price,
        seats_left=payload.seats_left,
        load_percent=getattr(payload, "load_percent", 0),
    )

    db.add(flight)
    db.commit()
    db.refresh(flight)

    return {
        "success": True,
        "message": "Рейс добавлен",
        "flight": build_flight_response(flight),
    }