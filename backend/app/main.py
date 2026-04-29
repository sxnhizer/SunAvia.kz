# backend/app/main.py
# ПРОВЕРЬ ЧТО ИМПОРТ И ПОДКЛЮЧЕНИЕ ВОТ ТАКИЕ

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import Base, engine
from .routers.auth import router as auth_router
from .routers.flights import router as flights_router
from .routers.bookings import router as bookings_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="SunAvia.kz API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(flights_router)
app.include_router(bookings_router)


@app.get("/")
def root():
    return {"message": "SunAvia.kz API is running"}