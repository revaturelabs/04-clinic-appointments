from fastapi import APIRouter, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.database import get_db
from app.utils.auth import get_current_user
from app.dao.doctor_dao import DoctorDAO
from app.utils.response_utils import success_response

router = APIRouter(prefix="/doctors", tags=["Doctors"])


@router.get("")
async def list_doctors(
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    dao = DoctorDAO(db)
    doctors = await dao.find_all()
    for doc in doctors:
        doc["_id"] = str(doc["_id"])
    return success_response(doctors)
