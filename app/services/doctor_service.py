from sqlalchemy.orm import Session

from app.models.doctor import Doctor
from app.repositories.doctor_repository import DoctorRepository
from app.schemas.doctor import DoctorCreate, DoctorUpdate


class DoctorService:

    @staticmethod
    def create_doctor(
        db: Session,
        doctor_data: DoctorCreate
    ) -> Doctor:

        existing_doctor = DoctorRepository.get_by_email(
            db,
            doctor_data.email
        )

        if existing_doctor:
            raise ValueError(
                "Doctor with this email already exists"
            )

        doctor = Doctor(
            full_name=doctor_data.full_name,
            specialization=doctor_data.specialization,
            qualification=doctor_data.qualification,
            phone_number=doctor_data.phone_number,
            email=doctor_data.email,
            consultation_fee=doctor_data.consultation_fee,
            available_timings=doctor_data.available_timings
        )

        return DoctorRepository.create(
            db,
            doctor
        )

    @staticmethod
    def get_doctor(
        db: Session,
        doctor_id: int
    ) -> Doctor:

        doctor = DoctorRepository.get_by_id(
            db,
            doctor_id
        )

        if not doctor or not doctor.is_active:
            raise ValueError("Doctor not found")

        return doctor

    @staticmethod
    def get_doctors(
        db: Session
    ) -> list[Doctor]:

        return DoctorRepository.get_all(db)

    @staticmethod
    def update_doctor(
        db: Session,
        doctor_id: int,
        doctor_data: DoctorUpdate
    ) -> Doctor:

        doctor = DoctorRepository.get_by_id(
            db,
            doctor_id
        )

        if not doctor or not doctor.is_active:
            raise ValueError("Doctor not found")

        update_data = doctor_data.model_dump(
            exclude_unset=True
        )

        if "email" in update_data:
            existing_doctor = DoctorRepository.get_by_email(
                db,
                update_data["email"]
            )

            if (
                existing_doctor
                and existing_doctor.id != doctor.id
            ):
                raise ValueError(
                    "Another doctor already uses this email"
                )

        for field, value in update_data.items():
            setattr(doctor, field, value)

        return DoctorRepository.update(
            db,
            doctor
        )

    @staticmethod
    def delete_doctor(
        db: Session,
        doctor_id: int
    ) -> None:

        doctor = DoctorRepository.get_by_id(
            db,
            doctor_id
        )

        if not doctor or not doctor.is_active:
            raise ValueError("Doctor not found")

        DoctorRepository.delete(
            db,
            doctor
        )


    @staticmethod
    def search_doctors(
        db: Session,
        name: str | None = None,
        specialization: str | None = None
    ):

        return DoctorRepository.search(
            db,
            name,
            specialization
        )