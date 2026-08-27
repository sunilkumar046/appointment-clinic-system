from sqlalchemy.orm import Session

from app.models.patient import Patient
from app.repositories.patient_repository import PatientRepository
from app.schemas.patient import PatientCreate, PatientUpdate


class PatientService:

    @staticmethod
    def create_patient(
        db: Session,
        patient_data: PatientCreate
    ) -> Patient:

        patient = Patient(
            full_name=patient_data.full_name,
            age=patient_data.age,
            gender=patient_data.gender,
            phone_number=patient_data.phone_number,
            address=patient_data.address,
            blood_group=patient_data.blood_group,
            emergency_contact=patient_data.emergency_contact
        )

        return PatientRepository.create(
            db,
            patient
        )

    @staticmethod
    def get_patient(
        db: Session,
        patient_id: int
    ) -> Patient:

        patient = PatientRepository.get_by_id(
            db,
            patient_id
        )

        if not patient or not patient.is_active:
            raise ValueError("Patient not found")

        return patient

    @staticmethod
    def get_patients(
        db: Session
    ) -> list[Patient]:

        return PatientRepository.get_all(db)

    @staticmethod
    def update_patient(
        db: Session,
        patient_id: int,
        patient_data: PatientUpdate
    ) -> Patient:

        patient = PatientRepository.get_by_id(
            db,
            patient_id
        )

        if not patient or not patient.is_active:
            raise ValueError("Patient not found")

        update_data = patient_data.model_dump(
            exclude_unset=True
        )

        for field, value in update_data.items():
            setattr(patient, field, value)

        return PatientRepository.update(
            db,
            patient
        )

    @staticmethod
    def delete_patient(
        db: Session,
        patient_id: int
    ) -> None:

        patient = PatientRepository.get_by_id(
            db,
            patient_id
        )

        if not patient or not patient.is_active:
            raise ValueError("Patient not found")

        PatientRepository.delete(
            db,
            patient
        )


    @staticmethod
    def search_patients(
    db: Session,
    name: str | None = None
):
      return PatientRepository.search(
        db,
        name
    )  

    