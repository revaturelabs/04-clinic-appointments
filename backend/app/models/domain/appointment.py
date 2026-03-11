APPOINTMENT_STATUSES = ["scheduled", "confirmed", "completed", "cancelled", "no_show"]

TIME_SLOTS = [
    "09:00", "09:30", "10:00", "10:30", "11:00", "11:30",
    "12:00", "12:30", "14:00", "14:30", "15:00", "15:30",
    "16:00", "16:30", "17:00",
]

VALID_STATUS_TRANSITIONS = {
    "scheduled": ["confirmed", "cancelled", "no_show"],
    "confirmed": ["completed", "cancelled", "no_show"],
    "completed": [],
    "cancelled": [],
    "no_show": [],
}
