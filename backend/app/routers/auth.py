# backend/app/routers/auth.py
# ЗАМЕНИ ФАЙЛ ПОЛНОСТЬЮ

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import User
from ..schemas import (
    RegisterRequest,
    LoginRequest,
    AuthResponse,
    UpdateEmailRequest,
    UpdatePasswordRequest,
    UpdatePaymentMethodRequest,
    UpdatePassengerDocumentRequest,
)
from ..auth import hash_password, verify_password, create_access_token

router = APIRouter(prefix="/auth", tags=["Auth"])

ALLOWED_PAYMENT_METHODS = [
    "Kaspi",
    "Halyk Bank",
    "Freedom Bank",
    "Visa / Mastercard",
    "Наличные в офисе",
]


def build_user_response(user: User):
    return {
        "id": user.id,
        "full_name": user.full_name,
        "email": user.email,
        "is_active": user.is_active,
        "iin": user.iin,
        "document_type": user.document_type,
        "id_card_number": user.id_card_number,
        "id_card_issued_by": user.id_card_issued_by,
        "id_card_expiry_date": user.id_card_expiry_date,
        "passport_number": user.passport_number,
        "passport_expiry_date": user.passport_expiry_date,
        "last_name_en": user.last_name_en,
        "first_name_en": user.first_name_en,
        "default_payment_method": user.default_payment_method,
    }


@router.post("/register", response_model=AuthResponse)
def register(payload: RegisterRequest, db: Session = Depends(get_db)):
    email = payload.email.strip().lower()

    existing_user = db.query(User).filter(User.email == email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Пользователь с такой почтой уже существует")

    if len(payload.password) < 6:
        raise HTTPException(status_code=400, detail="Пароль должен быть минимум 6 символов")

    if len(payload.password.encode("utf-8")) > 72:
        raise HTTPException(status_code=400, detail="Пароль слишком длинный")

    new_user = User(
        full_name=payload.full_name.strip(),
        email=email,
        password_hash=hash_password(payload.password),
        default_payment_method="Kaspi",
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    token = create_access_token({
        "sub": str(new_user.id),
        "email": new_user.email,
    })

    return {
        "success": True,
        "message": "Регистрация успешна",
        "access_token": token,
        "token_type": "bearer",
        "user": build_user_response(new_user),
    }


@router.post("/login", response_model=AuthResponse)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    email = payload.email.strip().lower()

    user = db.query(User).filter(User.email == email).first()

    if not user:
        raise HTTPException(status_code=401, detail="Пользователь не найден")

    if not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Неверный пароль")

    token = create_access_token({
        "sub": str(user.id),
        "email": user.email,
    })

    return {
        "success": True,
        "message": "Вход выполнен успешно",
        "access_token": token,
        "token_type": "bearer",
        "user": build_user_response(user),
    }


@router.post("/update-email")
def update_email(payload: UpdateEmailRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == payload.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Пользователь не найден")

    new_email = payload.new_email.strip().lower()

    exists = db.query(User).filter(User.email == new_email, User.id != payload.user_id).first()
    if exists:
        raise HTTPException(status_code=400, detail="Эта почта уже занята")

    user.email = new_email
    db.commit()
    db.refresh(user)

    return {
        "success": True,
        "message": "Почта успешно обновлена",
        "user": build_user_response(user),
    }


@router.post("/update-password")
def update_password(payload: UpdatePasswordRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == payload.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Пользователь не найден")

    if not verify_password(payload.old_password, user.password_hash):
        raise HTTPException(status_code=400, detail="Старый пароль неверный")

    if len(payload.new_password) < 6:
        raise HTTPException(status_code=400, detail="Новый пароль должен быть минимум 6 символов")

    if len(payload.new_password.encode("utf-8")) > 72:
        raise HTTPException(status_code=400, detail="Пароль слишком длинный")

    user.password_hash = hash_password(payload.new_password)
    db.commit()

    return {
        "success": True,
        "message": "Пароль успешно обновлен",
    }


@router.post("/update-payment-method")
def update_payment_method(payload: UpdatePaymentMethodRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == payload.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Пользователь не найден")

    payment_method = payload.default_payment_method.strip()

    if payment_method not in ALLOWED_PAYMENT_METHODS:
        raise HTTPException(status_code=400, detail="Некорректный способ оплаты")

    user.default_payment_method = payment_method
    db.commit()
    db.refresh(user)

    return {
        "success": True,
        "message": "Способ оплаты сохранен",
        "user": build_user_response(user),
    }


@router.post("/update-document")
def update_document(payload: UpdatePassengerDocumentRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == payload.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Пользователь не найден")

    document_type = (payload.document_type or "").strip()

    if not payload.iin or not payload.iin.strip():
        raise HTTPException(status_code=400, detail="ИИН обязателен")

    if document_type not in ["Удостоверение личности РК", "Паспорт РК"]:
        raise HTTPException(status_code=400, detail="Неверный тип документа")

    user.iin = payload.iin.strip()
    user.document_type = document_type

    if document_type == "Удостоверение личности РК":
        if not payload.id_card_number or not payload.id_card_number.strip():
            raise HTTPException(status_code=400, detail="Введите номер удостоверения")

        if not payload.id_card_issued_by or not payload.id_card_issued_by.strip():
            raise HTTPException(status_code=400, detail="Введите кем выдано")

        if not payload.id_card_expiry_date or not payload.id_card_expiry_date.strip():
            raise HTTPException(status_code=400, detail="Введите дату окончания удостоверения")

        user.id_card_number = payload.id_card_number.strip()
        user.id_card_issued_by = payload.id_card_issued_by.strip()
        user.id_card_expiry_date = payload.id_card_expiry_date.strip()

        user.passport_number = None
        user.passport_expiry_date = None
        user.last_name_en = None
        user.first_name_en = None

    if document_type == "Паспорт РК":
        if not payload.passport_number or not payload.passport_number.strip():
            raise HTTPException(status_code=400, detail="Введите номер паспорта")

        if not payload.passport_expiry_date or not payload.passport_expiry_date.strip():
            raise HTTPException(status_code=400, detail="Введите дату окончания паспорта")

        if not payload.last_name_en or not payload.last_name_en.strip():
            raise HTTPException(status_code=400, detail="Введите фамилию на английском")

        if not payload.first_name_en or not payload.first_name_en.strip():
            raise HTTPException(status_code=400, detail="Введите имя на английском")

        user.passport_number = payload.passport_number.strip().upper()
        user.passport_expiry_date = payload.passport_expiry_date.strip()
        user.last_name_en = payload.last_name_en.strip().upper()
        user.first_name_en = payload.first_name_en.strip().upper()

        user.id_card_number = None
        user.id_card_issued_by = None
        user.id_card_expiry_date = None

    db.commit()
    db.refresh(user)

    return {
        "success": True,
        "message": "Документ пассажира сохранен",
        "user": build_user_response(user),
    }