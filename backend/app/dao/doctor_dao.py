from motor.motor_asyncio import AsyncIOMotorDatabase
from bson import ObjectId


class DoctorDAO:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db.doctors

    async def find_by_id(self, doctor_id: str) -> dict | None:
        return await self.collection.find_one({"_id": ObjectId(doctor_id)})

    async def find_all(self) -> list[dict]:
        cursor = self.collection.find({}).sort("name", 1)
        return await cursor.to_list(length=100)
