from sqlalchemy.orm import Session

from app.models.medical_record import MedicalRecord


class MedicalRecordRepository:

    @staticmethod
    def create(
        db: Session,
        medical_record: MedicalRecord
    ) -> MedicalRecord:

        db.add(medical_record)
        db.commit()
        db.refresh(medical_record)

        return medical_record

    @staticmethod
    def get_by_id(
        db: Session,
        record_id: int
    ) -> MedicalRecord | None:

        return (
            db.query(MedicalRecord)
            .filter(MedicalRecord.id == record_id)
            .first()
        )

    @staticmethod
    def get_by_patient_id(
        db: Session,
        patient_id: int
    ) -> list[MedicalRecord]:

        return (
            db.query(MedicalRecord)
            .filter(MedicalRecord.patient_id == patient_id)
            .all()
        )