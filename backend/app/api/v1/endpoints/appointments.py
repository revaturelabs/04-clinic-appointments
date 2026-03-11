from fastapi import APIRouter, Depends, HTTPException, Query
from motor.motor_asyncio import AsyncIOMotorDatabase
from typing import Optional
from app.database import get_db
from app.utils.auth import get_current_user
from app.controllers.appointment_controller import AppointmentController
from app.models.schemas.appointment import (
    AppointmentCreateSchema,
    AppointmentUpdateSchema,
    AppointmentListParams,
)

router = APIRouter(prefix="/appointments", tags=["Appointments"])


@router.post("")
async def create_appointment(
    body: AppointmentCreateSchema,
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    controller = AppointmentController(db)
    return await controller.create_appointment(body, current_user)


@router.get("")
async def list_appointments(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    status: Optional[str] = Query(None),
    doctor_id: Optional[str] = Query(None),
    date: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    params = AppointmentListParams(
        page=page,
        limit=limit,
        status=status,
        doctor_id=doctor_id,
        date=date,
        search=search,
    )
    controller = AppointmentController(db)
    return await controller.list_appointments(params, current_user)


@router.get("/{appointment_id}")
async def get_appointment(
    appointment_id: str,
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    controller = AppointmentController(db)
    return await controller.get_appointment(appointment_id, current_user)


@router.put("/{appointment_id}")
async def update_appointment(
    appointment_id: str,
    body: AppointmentUpdateSchema,
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    controller = AppointmentController(db)
    return await controller.update_appointment(appointment_id, body, current_user)


# --- UC-03 Stub: Cancel/Reschedule Appointment ---
@router.post("/{appointment_id}/cancel")
async def cancel_appointment(appointment_id: str):
    raise HTTPException(
        status_code=501,
        detail="Not implemented — reserved for candidate assessment",
    )


@router.post("/{appointment_id}/reschedule")
async def reschedule_appointment(appointment_id: str):
    raise HTTPException(
        status_code=501,
        detail="Not implemented — reserved for candidate assessment",
    )


# --- UC-04 Stub: Reminder Dashboard ---
@router.get("/reminders/dashboard")
async def reminder_dashboard():
    raise HTTPException(
        status_code=501,
        detail="Not implemented — reserved for candidate assessment",
    )
