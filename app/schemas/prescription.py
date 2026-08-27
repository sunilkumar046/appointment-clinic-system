from datetime import date, datetime

from pydantic import BaseModel, Field


class PrescriptionCreate(BaseModel):
    appointment_id: int = Field(gt=0)

    diagnosis: str = Field(
        min_length=2,
        max_length=1000
    )

    medicines: str = Field(
        min_length=2,
        max_length=2000
    )

    dosage: str = Field(
        min_length=2,
        max_length=1000
    )

    instructions: str | None = Field(
        default=None,
        max_length=2000
    )

    follow_up_date: date | None = None


class PrescriptionUpdate(BaseModel):
    diagnosis: str | None = Field(
        default=None,
        min_length=2,
        max_length=1000
    )

    medicines: str | None = Field(
        default=None,
        min_length=2,
        max_length=2000
    )

    dosage: str | None = Field(
        default=None,
        min_length=2,
        max_length=1000
    )

    instructions: str | None = Field(
        default=None,
        max_length=2000
    )

    follow_up_date: date | None = None


class PrescriptionResponse(BaseModel):
    id: int

    appointment_id: int
    doctor_id: int
    patient_id: int

    diagnosis: str
    medicines: str
    dosage: str
    instructions: str | None
    follow_up_date: date | None

    created_at: datetime
    updated_at: datetime

    model_config = {
        "from_attributes": True
    }