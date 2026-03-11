import pytest
import pytest_asyncio
import time
from httpx import AsyncClient, ASGITransport
from motor.motor_asyncio import AsyncIOMotorClient
import bcrypt
from datetime import datetime, timezone
from app.main import app
from app.database import get_db
from app.utils.auth import create_access_token

_ts = str(int(time.time()))

TEST_MONGO_URI = "mongodb://localhost:27017"
TEST_DB_NAME = "clinic_appointments_test_db"


@pytest_asyncio.fixture
async def test_db():
    client = AsyncIOMotorClient(TEST_MONGO_URI)
    db = client[TEST_DB_NAME]
    await db.users.drop()
    await db.appointments.drop()
    await db.doctors.drop()
    yield db
    await db.users.drop()
    await db.appointments.drop()
    await db.doctors.drop()
    client.close()


@pytest_asyncio.fixture
async def admin_user(test_db):
    now = datetime.now(timezone.utc)
    user_doc = {
        "name": "Test Admin",
        "email": f"testadmin_{_ts}@test.com",
        "password": bcrypt.hashpw("Admin@123".encode("utf-8"), bcrypt.gensalt()).decode("utf-8"),
        "role": "admin",
        "created_at": now,
        "updated_at": now,
    }
    result = await test_db.users.insert_one(user_doc)
    user_doc["_id"] = result.inserted_id
    return user_doc


@pytest_asyncio.fixture
async def test_doctor(test_db):
    now = datetime.now(timezone.utc)
    doctor_doc = {
        "name": "Dr. Test Doctor",
        "specialization": "General Medicine",
        "phone": "+1-555-0000",
        "email": f"test.doctor_{_ts}@clinic.com",
        "created_at": now,
        "updated_at": now,
    }
    result = await test_db.doctors.insert_one(doctor_doc)
    doctor_doc["_id"] = result.inserted_id
    return doctor_doc


@pytest_asyncio.fixture
async def auth_headers(admin_user):
    token = create_access_token(
        {"sub": str(admin_user["_id"]), "role": admin_user["role"]}
    )
    return {"Authorization": f"Bearer {token}"}


@pytest_asyncio.fixture
async def client(test_db):
    async def override_get_db():
        return test_db

    app.dependency_overrides[get_db] = override_get_db
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
    app.dependency_overrides.clear()


@pytest_asyncio.fixture
async def sample_appointment(test_db, admin_user, test_doctor):
    now = datetime.now(timezone.utc)
    appointment = {
        "appointment_number": f"APT-TEST-{_ts}",
        "patient_name": "Test Patient",
        "patient_phone": "+1-555-9999",
        "patient_email": "test.patient@email.com",
        "doctor_id": str(test_doctor["_id"]),
        "doctor_name": "Dr. Test Doctor",
        "date": "2099-12-31",
        "time_slot": "09:00",
        "reason": "Test appointment for unit tests",
        "status": "scheduled",
        "notes": None,
        "created_by": str(admin_user["_id"]),
        "created_by_name": "Test Admin",
        "version": 1,
        "created_at": now,
        "updated_at": now,
    }
    result = await test_db.appointments.insert_one(appointment)
    appointment["_id"] = result.inserted_id
    return appointment
