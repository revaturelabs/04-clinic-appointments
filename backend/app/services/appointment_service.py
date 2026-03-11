from datetime import datetime, timezone
from app.dao.appointment_dao import AppointmentDAO
from app.dao.doctor_dao import DoctorDAO
from app.exceptions import (
    ResourceNotFoundException,
    ConflictException,
    ValidationException,
    DuplicateResourceException,
)
from app.models.domain.appointment import VALID_STATUS_TRANSITIONS, TIME_SLOTS
from app.utils.id_generator import generate_appointment_number
from app.utils.date_utils import utc_now
from app.logger import get_logger

logger = get_logger(__name__)


class AppointmentService:
    def __init__(self, dao: AppointmentDAO, doctor_dao: DoctorDAO):
        self.dao = dao
        self.doctor_dao = doctor_dao

    async def create_appointment(self, data: dict, user: dict) -> dict:
        logger.info(f"Creating appointment | user={user['_id']} patient={data['patient_name']}")

        # Validate time_slot
        if data["time_slot"] not in TIME_SLOTS:
            raise ValidationException(
                f"Invalid time slot '{data['time_slot']}'. Valid slots: {', '.join(TIME_SLOTS)}"
            )

        # Validate future date
        appointment_date = datetime.strptime(data["date"], "%Y-%m-%d").date()
        today = datetime.now(timezone.utc).date()
        if appointment_date < today:
            raise ValidationException("Appointment date must be today or a future date")

        # Validate doctor exists
        doctor = await self.doctor_dao.find_by_id(data["doctor_id"])
        if not doctor:
            raise ResourceNotFoundException("Doctor", data["doctor_id"])

        # Check for double booking
        is_double = await self.dao.find_double_booking(
            data["doctor_id"], data["date"], data["time_slot"]
        )
        if is_double:
            raise DuplicateResourceException(
                "doctor+date+time_slot",
                f"{doctor['name']} on {data['date']} at {data['time_slot']}",
            )

        # Generate unique appointment number
        appointment_number = generate_appointment_number()
        while await self.dao.find_by_appointment_number_exists(appointment_number):
            appointment_number = generate_appointment_number()

        now = utc_now()
        appointment_doc = {
            "appointment_number": appointment_number,
            "patient_name": data["patient_name"],
            "patient_phone": data["patient_phone"],
            "patient_email": data.get("patient_email"),
            "doctor_id": data["doctor_id"],
            "doctor_name": doctor["name"],
            "date": data["date"],
            "time_slot": data["time_slot"],
            "reason": data["reason"],
            "status": "scheduled",
            "notes": None,
            "created_by": user["_id"],
            "created_by_name": user.get("name", ""),
            "version": 1,
            "created_at": now,
            "updated_at": now,
        }
        result = await self.dao.create(appointment_doc)
        logger.info(f"Appointment created | appointment_number={appointment_number}")
        return self._serialize(result)

    async def get_appointment(self, appointment_id: str) -> dict:
        logger.info(f"Fetching appointment | id={appointment_id}")
        appointment = await self.dao.find_by_id(appointment_id)
        if not appointment:
            logger.warning(f"Appointment not found | id={appointment_id}")
            raise ResourceNotFoundException("Appointment", appointment_id)
        return self._serialize(appointment)

    async def list_appointments(
        self,
        page: int,
        limit: int,
        status: str | None = None,
        doctor_id: str | None = None,
        date: str | None = None,
        search: str | None = None,
    ) -> tuple[list[dict], int]:
        logger.info(f"Listing appointments | page={page} limit={limit} status={status}")
        filter_dict: dict = {}
        if status:
            filter_dict["status"] = status
        if doctor_id:
            filter_dict["doctor_id"] = doctor_id
        if date:
            filter_dict["date"] = date
        if search:
            filter_dict["$or"] = [
                {"patient_name": {"$regex": search, "$options": "i"}},
                {"appointment_number": {"$regex": search, "$options": "i"}},
                {"patient_phone": {"$regex": search, "$options": "i"}},
                {"doctor_name": {"$regex": search, "$options": "i"}},
            ]

        skip = (page - 1) * limit
        appointments = await self.dao.find_many(filter_dict, skip, limit)
        total = await self.dao.count(filter_dict)
        return [self._serialize(a) for a in appointments], total

    async def update_appointment(self, appointment_id: str, data: dict, user: dict) -> dict:
        logger.info(f"Updating appointment | id={appointment_id} user={user['_id']}")
        version = data.pop("version")
        existing = await self.dao.find_by_id(appointment_id)
        if not existing:
            logger.warning(f"Appointment not found for update | id={appointment_id}")
            raise ResourceNotFoundException("Appointment", appointment_id)

        if "status" in data and data["status"]:
            current_status = existing["status"]
            new_status = data["status"]
            allowed = VALID_STATUS_TRANSITIONS.get(current_status, [])
            if new_status not in allowed:
                msg = f"Cannot transition from '{current_status}' to '{new_status}'"
                logger.warning(f"Invalid status transition | {msg}")
                raise ValidationException(msg)

        update_data = {k: v for k, v in data.items() if v is not None}
        update_data["updated_at"] = utc_now()

        result = await self.dao.update(appointment_id, version, update_data)
        if not result:
            logger.warning(f"Concurrent edit conflict | id={appointment_id}")
            raise ConflictException(
                "Record was modified by another user. Please refresh and try again."
            )
        logger.info(f"Appointment updated | id={appointment_id}")
        return self._serialize(result)

    @staticmethod
    def _serialize(doc: dict) -> dict:
        doc["_id"] = str(doc["_id"])
        if doc.get("created_at"):
            doc["created_at"] = doc["created_at"].isoformat()
        if doc.get("updated_at"):
            doc["updated_at"] = doc["updated_at"].isoformat()
        return doc
