from pydantic import BaseModel, EmailStr, Field


class DoctorCreate(BaseModel):
    full_name: str = Field(
        min_length=2,
        max_length=100
    )

    specialization: str = Field(
        min_length=2,
        max_length=100
    )

    qualification: str = Field(
        min_length=2,
        max_length=150
    )

    phone_number: str = Field(
        min_length=10,
        max_length=20
    )

    email: EmailStr

    consultation_fee: float = Field(
        gt=0
    )

    available_timings: str | None = None


class DoctorUpdate(BaseModel):
    full_name: str | None = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    specialization: str | None = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    qualification: str | None = Field(
        default=None,
        min_length=2,
        max_length=150
    )

    phone_number: str | None = Field(
        default=None,
        min_length=10,
        max_length=20
    )

    email: EmailStr | None = None

    consultation_fee: float | None = Field(
        default=None,
        gt=0
    )

    available_timings: str | None = None


class DoctorResponse(BaseModel):
    id: int
    full_name: str
    specialization: str
    qualification: str
    phone_number: str
    email: EmailStr
    consultation_fee: float
    available_timings: str | None
    is_active: bool

    model_config = {
        "from_attributes": True #it allows pydantic to con sqlalobj into response schema
    }
