from sqlalchemy.orm import Session

from app.models.patient import Patient


class PatientRepository:

    @staticmethod
    def create(
        db: Session,
        patient: Patient
    ) -> Patient:

        db.add(patient)
        db.commit()
        db.refresh(patient)

        return patient

    @staticmethod
    def get_by_id(
        db: Session,
        patient_id: int
    ) -> Patient | None:

        return (
            db.query(Patient)
            .filter(Patient.id == patient_id)
            .first()
        )

    @staticmethod
    def get_all(
        db: Session
    ) -> list[Patient]:

        return (
            db.query(Patient)
            .filter(Patient.is_active == True)
            .all()
        )

    @staticmethod
    def search(
        db: Session,
        name: str | None = None
    ) -> list[Patient]:

        query = (
            db.query(Patient)
            .filter(Patient.is_active == True)
        )

        if name:
            query = query.filter(
                Patient.full_name.ilike(f"%{name}%")
            )

        return query.all()

    @staticmethod
    def update(
        db: Session,
        patient: Patient
    ) -> Patient:

        db.commit()
        db.refresh(patient)

        return patient

    @staticmethod
    def delete(
        db: Session,
        patient: Patient
    ) -> None:

        patient.is_active = False

        db.commit()