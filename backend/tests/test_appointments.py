import pytest


@pytest.mark.asyncio
async def test_create_appointment_success(client, auth_headers, test_doctor):
    payload = {
        "patient_name": "Jane Doe",
        "patient_phone": "+1-555-2222",
        "patient_email": "jane@email.com",
        "doctor_id": str(test_doctor["_id"]),
        "date": "2099-06-15",
        "time_slot": "10:00",
        "reason": "Routine checkup",
    }
    response = await client.post(
        "/api/v1/appointments", json=payload, headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "appointment_number" in data["data"]
    assert data["data"]["status"] == "scheduled"


@pytest.mark.asyncio
async def test_create_appointment_missing_patient_name(client, auth_headers):
    payload = {
        "patient_phone": "+1-555-2222",
        "doctor_id": "fakeid",
        "date": "2099-06-15",
        "time_slot": "10:00",
        "reason": "Checkup",
    }
    response = await client.post(
        "/api/v1/appointments", json=payload, headers=auth_headers
    )
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_create_appointment_past_date(client, auth_headers, test_doctor):
    payload = {
        "patient_name": "Past Patient",
        "patient_phone": "+1-555-3333",
        "doctor_id": str(test_doctor["_id"]),
        "date": "2020-01-01",
        "time_slot": "09:00",
        "reason": "Past date test",
    }
    response = await client.post(
        "/api/v1/appointments", json=payload, headers=auth_headers
    )
    assert response.status_code == 422
    data = response.json()
    assert data["success"] is False
    assert data["error_code"] == "VALIDATION_ERROR"


@pytest.mark.asyncio
async def test_create_appointment_double_booking(client, auth_headers, test_doctor):
    payload = {
        "patient_name": "First Patient",
        "patient_phone": "+1-555-4444",
        "doctor_id": str(test_doctor["_id"]),
        "date": "2099-07-20",
        "time_slot": "14:00",
        "reason": "First booking",
    }
    response1 = await client.post(
        "/api/v1/appointments", json=payload, headers=auth_headers
    )
    assert response1.status_code == 200

    payload2 = {
        "patient_name": "Second Patient",
        "patient_phone": "+1-555-5555",
        "doctor_id": str(test_doctor["_id"]),
        "date": "2099-07-20",
        "time_slot": "14:00",
        "reason": "Double booking attempt",
    }
    response2 = await client.post(
        "/api/v1/appointments", json=payload2, headers=auth_headers
    )
    assert response2.status_code == 409
    data = response2.json()
    assert data["success"] is False
    assert data["error_code"] == "DUPLICATE_RESOURCE"


@pytest.mark.asyncio
async def test_list_appointments_success(client, auth_headers):
    response = await client.get("/api/v1/appointments", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "pagination" in data


@pytest.mark.asyncio
async def test_list_appointments_with_filter(client, auth_headers):
    response = await client.get(
        "/api/v1/appointments?status=scheduled", headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True


@pytest.mark.asyncio
async def test_get_appointment_not_found(client, auth_headers):
    response = await client.get(
        "/api/v1/appointments/000000000000000000000000", headers=auth_headers
    )
    assert response.status_code == 404
    data = response.json()
    assert data["success"] is False
    assert data["error_code"] == "RESOURCE_NOT_FOUND"


@pytest.mark.asyncio
async def test_get_appointment_success(client, auth_headers, sample_appointment):
    appointment_id = str(sample_appointment["_id"])
    response = await client.get(
        f"/api/v1/appointments/{appointment_id}", headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["data"]["appointment_number"].startswith("APT-TEST-")


@pytest.mark.asyncio
async def test_stub_cancel_returns_501(client, auth_headers):
    response = await client.post(
        "/api/v1/appointments/fakeid/cancel", headers=auth_headers
    )
    assert response.status_code == 501


@pytest.mark.asyncio
async def test_stub_reschedule_returns_501(client, auth_headers):
    response = await client.post(
        "/api/v1/appointments/fakeid/reschedule", headers=auth_headers
    )
    assert response.status_code == 501


@pytest.mark.asyncio
async def test_unauthenticated_request_returns_error(client):
    response = await client.get("/api/v1/appointments")
    assert response.status_code in [403, 422]
