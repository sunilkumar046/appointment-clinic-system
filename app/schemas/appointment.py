from datetime import date, datetime

from pydantic import BaseModel, Field


class AppointmentCreate(BaseModel):
    patient_id: int = Field(gt=0)

    doctor_id: int = Field(gt=0)

    appointment_date: date

    time_slot: str = Field(
        min_length=3,
        max_length=50
    )

    reason_for_visit: str | None = Field(
        default=None,
        max_length=500
    )


class AppointmentUpdate(BaseModel):
    appointment_date: date | None = None

    time_slot: str | None = Field(
        default=None,
        min_length=3,
        max_length=50
    )

    reason_for_visit: str | None = Field(
        default=None,
        max_length=500
    )

    status: str | None = None


class AppointmentResponse(BaseModel):
    id: int
    appointment_number: str

    patient_id: int
    doctor_id: int

    appointment_date: date
    time_slot: str

    reason_for_visit: str | None

    status: str

    created_at: datetime
    updated_at: datetime

    model_config = {
        "from_attributes": True
    }