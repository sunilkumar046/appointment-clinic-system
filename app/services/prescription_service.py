from sqlalchemy.orm import Session

from app.models.prescription import Prescription
from app.models.doctor import Doctor

from app.repositories.appointment_repository import (
    AppointmentRepository
)
from app.repositories.prescription_repository import (
    PrescriptionRepository
)

from app.schemas.prescription import (
    PrescriptionCreate,
    PrescriptionUpdate,
)


class PrescriptionService:

    @staticmethod
    def create_prescription(
        db: Session,
        prescription_data: PrescriptionCreate,
        doctor_email: str
    ) -> Prescription:

        # 1. Find the doctor using the logged-in user's email
        doctor = (
            db.query(Doctor)
            .filter(
                Doctor.email == doctor_email,
                Doctor.is_active == True
            )
            .first()
        )

        if not doctor:
            raise ValueError(
                "Doctor profile not found for this user"
            )

        # 2. Find the appointment
        appointment = AppointmentRepository.get_by_id(
            db,
            prescription_data.appointment_id
        )

        if not appointment:
            raise ValueError(
                "Appointment not found"
            )

        # 3. Make sure this appointment belongs
        #    to the logged-in doctor
        if appointment.doctor_id != doctor.id:
            raise ValueError(
                "You can only create prescriptions "
                "for your own appointments"
            )

        # 4. Appointment must be completed
        if appointment.status != "COMPLETED":
            raise ValueError(
                "Prescription can only be created "
                "for a completed appointment"
            )

        # 5. Create prescription
        #    Use trusted database values for
        #    patient and doctor
        prescription = Prescription(
            appointment_id=appointment.id,
            doctor_id=doctor.id,
            patient_id=appointment.patient_id,
            diagnosis=prescription_data.diagnosis,
            medicines=prescription_data.medicines,
            dosage=prescription_data.dosage,
            instructions=prescription_data.instructions,
            follow_up_date=prescription_data.follow_up_date,
        )

        return PrescriptionRepository.create(
            db,
            prescription
        )

    @staticmethod
    def get_prescription(
        db: Session,
        prescription_id: int
    ) -> Prescription:

        prescription = (
            PrescriptionRepository.get_by_id(
                db,
                prescription_id
            )
        )

        if not prescription:
            raise ValueError(
                "Prescription not found"
            )

        return prescription

    @staticmethod
    def get_prescriptions(
        db: Session,
        patient_id: int | None = None
    ) -> list[Prescription]:

        if patient_id:
            return (
                PrescriptionRepository.get_by_patient(
                    db,
                    patient_id
                )
            )

        return PrescriptionRepository.get_all(db)

    @staticmethod
    def update_prescription(
        db: Session,
        prescription_id: int,
        prescription_data: PrescriptionUpdate,
        doctor_email: str
    ) -> Prescription:

        # 1. Find logged-in doctor
        doctor = (
            db.query(Doctor)
            .filter(
                Doctor.email == doctor_email,
                Doctor.is_active == True
            )
            .first()
        )

        if not doctor:
            raise ValueError(
                "Doctor profile not found for this user"
            )

        # 2. Find prescription
        prescription = (
            PrescriptionRepository.get_by_id(
                db,
                prescription_id
            )
        )

        if not prescription:
            raise ValueError(
                "Prescription not found"
            )

        # 3. Only the doctor who created
        #    the prescription can update it
        if prescription.doctor_id != doctor.id:
            raise ValueError(
                "You can only update your own prescriptions"
            )

        # 4. Update only provided fields
        update_data = prescription_data.model_dump(
            exclude_unset=True
        )

        for field, value in update_data.items():
            setattr(
                prescription,
                field,
                value
            )

        return PrescriptionRepository.update(
            db,
            prescription
        )