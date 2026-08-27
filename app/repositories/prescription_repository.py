from sqlalchemy.orm import Session

from app.models.prescription import Prescription


class PrescriptionRepository:

    @staticmethod
    def create(
        db: Session,
        prescription: Prescription
    ) -> Prescription:

        db.add(prescription)
        db.commit()
        db.refresh(prescription)

        return prescription

    @staticmethod
    def get_by_id(
        db: Session,
        prescription_id: int
    ) -> Prescription | None:

        return (
            db.query(Prescription)
            .filter(
                Prescription.id == prescription_id
            )
            .first()
        )

    @staticmethod
    def get_all(
        db: Session
    ) -> list[Prescription]:

        return (
            db.query(Prescription)
            .order_by(
                Prescription.created_at.desc()
            )
            .all()
        )

    @staticmethod
    def get_by_patient(
        db: Session,
        patient_id: int
    ) -> list[Prescription]:

        return (
            db.query(Prescription)
            .filter(
                Prescription.patient_id == patient_id
            )
            .order_by(
                Prescription.created_at.desc()
            )
            .all()
        )

    @staticmethod
    def update(
        db: Session,
        prescription: Prescription
    ) -> Prescription:

        db.commit()
        db.refresh(prescription)

        return prescription