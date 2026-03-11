from pydantic import BaseModel, Field
from typing import Optional


class AppointmentCreateSchema(BaseModel):
    patient_name: str = Field(..., min_length=1, max_length=200)
    patient_phone: str = Field(..., min_length=1, max_length=20)
    patient_email: Optional[str] = Field(None, max_length=200)
    doctor_id: str = Field(..., min_length=1)
    date: str = Field(..., pattern=r"^\d{4}-\d{2}-\d{2}$")
    time_slot: str = Field(..., min_length=1)
    reason: str = Field(..., min_length=1, max_length=1000)


class AppointmentUpdateSchema(BaseModel):
    patient_name: Optional[str] = Field(None, min_length=1, max_length=200)
    patient_phone: Optional[str] = Field(None, min_length=1, max_length=20)
    patient_email: Optional[str] = Field(None, max_length=200)
    doctor_id: Optional[str] = None
    date: Optional[str] = Field(None, pattern=r"^\d{4}-\d{2}-\d{2}$")
    time_slot: Optional[str] = None
    reason: Optional[str] = Field(None, min_length=1, max_length=1000)
    status: Optional[str] = Field(
        None,
        pattern="^(scheduled|confirmed|completed|cancelled|no_show)$",
    )
    notes: Optional[str] = None
    version: int


class AppointmentListParams(BaseModel):
    page: int = Field(1, ge=1)
    limit: int = Field(10, ge=1, le=100)
    status: Optional[str] = None
    doctor_id: Optional[str] = None
    date: Optional[str] = None
    search: Optional[str] = None
