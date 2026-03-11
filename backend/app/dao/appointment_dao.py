from motor.motor_asyncio import AsyncIOMotorDatabase
from bson import ObjectId
from pymongo import ReturnDocument


class AppointmentDAO:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db.appointments

    async def create(self, data: dict) -> dict:
        result = await self.collection.insert_one(data)
        data["_id"] = result.inserted_id
        return data

    async def find_by_id(self, appointment_id: str) -> dict | None:
        return await self.collection.find_one({"_id": ObjectId(appointment_id)})

    async def find_by_appointment_number(self, appointment_number: str) -> dict | None:
        return await self.collection.find_one({"appointment_number": appointment_number})

    async def update(self, appointment_id: str, version: int, data: dict) -> dict | None:
        return await self.collection.find_one_and_update(
            {"_id": ObjectId(appointment_id), "version": version},
            {"$set": data, "$inc": {"version": 1}},
            return_document=ReturnDocument.AFTER,
        )

    async def find_many(self, filter_dict: dict, skip: int, limit: int) -> list[dict]:
        cursor = (
            self.collection.find(filter_dict)
            .sort("created_at", -1)
            .skip(skip)
            .limit(limit)
        )
        return await cursor.to_list(length=limit)

    async def count(self, filter_dict: dict) -> int:
        return await self.collection.count_documents(filter_dict)

    async def find_by_appointment_number_exists(self, appointment_number: str) -> bool:
        doc = await self.collection.find_one(
            {"appointment_number": appointment_number}, {"_id": 1}
        )
        return doc is not None

    async def find_double_booking(
        self, doctor_id: str, date: str, time_slot: str, exclude_id: str | None = None
    ) -> bool:
        filter_dict = {
            "doctor_id": doctor_id,
            "date": date,
            "time_slot": time_slot,
            "status": {"$nin": ["cancelled"]},
        }
        if exclude_id:
            filter_dict["_id"] = {"$ne": ObjectId(exclude_id)}
        doc = await self.collection.find_one(filter_dict, {"_id": 1})
        return doc is not None
