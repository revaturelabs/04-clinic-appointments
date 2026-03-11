import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import bcrypt
from datetime import datetime, timezone, timedelta


MONGO_URI = "mongodb://localhost:27017"
MONGO_DB_NAME = "clinic_appointments_db"

USERS = [
    {
        "name": "Admin User",
        "email": "admin@test.com",
        "password": "Admin@123",
        "role": "admin",
    },
    {
        "name": "Dr. Sarah Johnson",
        "email": "doctor@test.com",
        "password": "Doctor@123",
        "role": "doctor",
    },
    {
        "name": "Front Desk",
        "email": "receptionist@test.com",
        "password": "Receptionist@123",
        "role": "receptionist",
    },
]

DOCTORS = [
    {
        "name": "Dr. Sarah Johnson",
        "specialization": "General Medicine",
        "phone": "+1-555-0101",
        "email": "sarah.johnson@clinic.com",
    },
    {
        "name": "Dr. Michael Chen",
        "specialization": "Pediatrics",
        "phone": "+1-555-0102",
        "email": "michael.chen@clinic.com",
    },
    {
        "name": "Dr. Emily Williams",
        "specialization": "Dermatology",
        "phone": "+1-555-0103",
        "email": "emily.williams@clinic.com",
    },
    {
        "name": "Dr. Robert Davis",
        "specialization": "Orthopedics",
        "phone": "+1-555-0104",
        "email": "robert.davis@clinic.com",
    },
]


async def seed():
    client = AsyncIOMotorClient(MONGO_URI)
    db = client[MONGO_DB_NAME]

    # Seed users
    user_ids = {}
    for user_data in USERS:
        existing = await db.users.find_one({"email": user_data["email"]})
        if existing:
            print(f"  User '{user_data['email']}' already exists, skipping.")
            user_ids[user_data["role"]] = str(existing["_id"])
            continue
        now = datetime.now(timezone.utc)
        doc = {
            "name": user_data["name"],
            "email": user_data["email"],
            "password": bcrypt.hashpw(user_data["password"].encode("utf-8"), bcrypt.gensalt(rounds=12)).decode("utf-8"),
            "role": user_data["role"],
            "created_at": now,
            "updated_at": now,
        }
        result = await db.users.insert_one(doc)
        user_ids[user_data["role"]] = str(result.inserted_id)
        print(f"  Created user: {user_data['email']} / {user_data['password']}")

    # Seed doctors
    doctor_ids = {}
    for doc_data in DOCTORS:
        existing = await db.doctors.find_one({"name": doc_data["name"]})
        if existing:
            print(f"  Doctor '{doc_data['name']}' already exists, skipping.")
            doctor_ids[doc_data["name"]] = str(existing["_id"])
            continue
        now = datetime.now(timezone.utc)
        doc = {**doc_data, "created_at": now, "updated_at": now}
        result = await db.doctors.insert_one(doc)
        doctor_ids[doc_data["name"]] = str(result.inserted_id)
        print(f"  Created doctor: {doc_data['name']} ({doc_data['specialization']})")

    # Seed appointments
    tomorrow = (datetime.now(timezone.utc) + timedelta(days=1)).strftime("%Y-%m-%d")
    day_after = (datetime.now(timezone.utc) + timedelta(days=2)).strftime("%Y-%m-%d")
    yesterday = (datetime.now(timezone.utc) - timedelta(days=1)).strftime("%Y-%m-%d")

    appointments = [
        {
            "appointment_number": "APT-20260301-0001",
            "patient_name": "John Smith",
            "patient_phone": "+1-555-1001",
            "patient_email": "john.smith@email.com",
            "doctor_id": doctor_ids.get("Dr. Sarah Johnson", ""),
            "doctor_name": "Dr. Sarah Johnson",
            "date": tomorrow,
            "time_slot": "09:00",
            "reason": "Annual checkup and flu symptoms",
            "status": "scheduled",
            "notes": None,
            "created_by": user_ids.get("receptionist", ""),
            "created_by_name": "Front Desk",
            "version": 1,
        },
        {
            "appointment_number": "APT-20260301-0002",
            "patient_name": "Maria Garcia",
            "patient_phone": "+1-555-1002",
            "patient_email": "maria.garcia@email.com",
            "doctor_id": doctor_ids.get("Dr. Michael Chen", ""),
            "doctor_name": "Dr. Michael Chen",
            "date": tomorrow,
            "time_slot": "10:00",
            "reason": "Child vaccination — 6 month schedule",
            "status": "confirmed",
            "notes": "Please bring vaccination record",
            "created_by": user_ids.get("receptionist", ""),
            "created_by_name": "Front Desk",
            "version": 1,
        },
        {
            "appointment_number": "APT-20260302-0001",
            "patient_name": "David Lee",
            "patient_phone": "+1-555-1003",
            "patient_email": None,
            "doctor_id": doctor_ids.get("Dr. Emily Williams", ""),
            "doctor_name": "Dr. Emily Williams",
            "date": day_after,
            "time_slot": "14:00",
            "reason": "Skin rash consultation",
            "status": "scheduled",
            "notes": None,
            "created_by": user_ids.get("receptionist", ""),
            "created_by_name": "Front Desk",
            "version": 1,
        },
        {
            "appointment_number": "APT-20260228-0001",
            "patient_name": "Lisa Thompson",
            "patient_phone": "+1-555-1004",
            "patient_email": "lisa.t@email.com",
            "doctor_id": doctor_ids.get("Dr. Sarah Johnson", ""),
            "doctor_name": "Dr. Sarah Johnson",
            "date": yesterday,
            "time_slot": "11:00",
            "reason": "Follow-up for blood pressure monitoring",
            "status": "completed",
            "notes": "BP stable at 120/80. Continue current medication.",
            "created_by": user_ids.get("receptionist", ""),
            "created_by_name": "Front Desk",
            "version": 2,
        },
        {
            "appointment_number": "APT-20260228-0002",
            "patient_name": "Robert Wilson",
            "patient_phone": "+1-555-1005",
            "patient_email": "r.wilson@email.com",
            "doctor_id": doctor_ids.get("Dr. Robert Davis", ""),
            "doctor_name": "Dr. Robert Davis",
            "date": yesterday,
            "time_slot": "15:00",
            "reason": "Knee pain evaluation",
            "status": "no_show",
            "notes": "Patient did not arrive. Attempted phone reminder — no answer.",
            "created_by": user_ids.get("receptionist", ""),
            "created_by_name": "Front Desk",
            "version": 2,
        },
    ]

    for appt in appointments:
        existing = await db.appointments.find_one(
            {"appointment_number": appt["appointment_number"]}
        )
        if existing:
            print(f"  Appointment '{appt['appointment_number']}' already exists, skipping.")
            continue
        now = datetime.now(timezone.utc)
        appt["created_at"] = now
        appt["updated_at"] = now
        await db.appointments.insert_one(appt)
        print(
            f"  Created appointment: {appt['appointment_number']} — "
            f"{appt['patient_name']} with {appt['doctor_name']}"
        )

    print("\n--- Seed Summary ---")
    print(f"Users: {await db.users.count_documents({})}")
    print(f"Doctors: {await db.doctors.count_documents({})}")
    print(f"Appointments: {await db.appointments.count_documents({})}")
    print("Seed completed successfully.")

    client.close()


if __name__ == "__main__":
    asyncio.run(seed())
