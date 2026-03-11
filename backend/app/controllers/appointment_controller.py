from motor.motor_asyncio import AsyncIOMotorDatabase
from app.services.appointment_service import AppointmentService
from app.dao.appointment_dao import AppointmentDAO
from app.dao.doctor_dao import DoctorDAO
from app.models.schemas.appointment import (
    AppointmentCreateSchema,
    AppointmentUpdateSchema,
    AppointmentListParams,
)
from app.utils.response_utils import success_response, paginated_response
from app.logger import get_logger

logger = get_logger(__name__)


class AppointmentController:
    def __init__(self, db: AsyncIOMotorDatabase):
        dao = AppointmentDAO(db)
        doctor_dao = DoctorDAO(db)
        self.service = AppointmentService(dao, doctor_dao)

    async def create_appointment(self, data: AppointmentCreateSchema, user: dict) -> dict:
        logger.info(f"Controller: create_appointment | user={user['_id']}")
        appointment = await self.service.create_appointment(data.model_dump(), user)
        return success_response(appointment, "Appointment booked successfully")

    async def get_appointment(self, appointment_id: str, user: dict) -> dict:
        logger.info(f"Controller: get_appointment | id={appointment_id} user={user['_id']}")
        appointment = await self.service.get_appointment(appointment_id)
        return success_response(appointment)

    async def list_appointments(self, params: AppointmentListParams, user: dict) -> dict:
        logger.info(f"Controller: list_appointments | user={user['_id']} page={params.page}")
        appointments, total = await self.service.list_appointments(
            page=params.page,
            limit=params.limit,
            status=params.status,
            doctor_id=params.doctor_id,
            date=params.date,
            search=params.search,
        )
        return paginated_response(appointments, total, params.page, params.limit)

    async def update_appointment(
        self, appointment_id: str, data: AppointmentUpdateSchema, user: dict
    ) -> dict:
        logger.info(f"Controller: update_appointment | id={appointment_id} user={user['_id']}")
        appointment = await self.service.update_appointment(
            appointment_id, data.model_dump(), user
        )
        return success_response(appointment, "Appointment updated successfully")
