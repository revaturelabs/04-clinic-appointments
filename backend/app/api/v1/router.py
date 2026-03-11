from fastapi import APIRouter
from app.api.v1.endpoints.auth import router as auth_router
from app.api.v1.endpoints.appointments import router as appointments_router
from app.api.v1.endpoints.doctors import router as doctors_router

api_router = APIRouter()
api_router.include_router(auth_router)
api_router.include_router(appointments_router)
api_router.include_router(doctors_router)
