from pydantic import BaseModel, Field


class PatientCreate(BaseModel):
    full_name: str = Field(
        min_length=2,
        max_length=100
    )

    age: int = Field(
        gt=0,
        le=120
    )

    gender: str = Field(
        min_length=1,
        max_length=20
    )

    phone_number: str = Field(
        min_length=10,
        max_length=20
    )

    address: str = Field(
        min_length=5,
        max_length=500
    )

    blood_group: str | None = Field(
        default=None,
        max_length=5
    )

    emergency_contact: str = Field(
        min_length=10,
        max_length=20
    )


class PatientUpdate(BaseModel):
    full_name: str | None = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    age: int | None = Field(
        default=None,
        gt=0,
        le=120
    )

    gender: str | None = Field(
        default=None,
        min_length=1,
        max_length=20
    )

    phone_number: str | None = Field(
        default=None,
        min_length=10,
        max_length=20
    )

    address: str | None = Field(
        default=None,
        min_length=5,
        max_length=500
    )

    blood_group: str | None = Field(
        default=None,
        max_length=5
    )

    emergency_contact: str | None = Field(
        default=None,
        min_length=10,
        max_length=20
    )


class PatientResponse(BaseModel):
    id: int
    full_name: str
    age: int
    gender: str
    phone_number: str
    address: str
    blood_group: str | None
    emergency_contact: str
    is_active: bool

    model_config = {
        "from_attributes": True
    }