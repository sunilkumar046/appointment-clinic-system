from datetime import date

from sqlalchemy.orm import Session

from app.models.appointment import Appointment
from app.models.patient import Patient
from app.models.doctor import Doctor


class AppointmentRepository:

    @staticmethod
    def create(
        db: Session,
        appointment: Appointment
    ) -> Appointment:

        db.add(appointment)
        db.commit()
        db.refresh(appointment)

        return appointment

    @staticmethod
    def get_by_id(
        db: Session,
        appointment_id: int
    ) -> Appointment | None:

        return (
            db.query(Appointment)
            .filter(
                Appointment.id == appointment_id
            )
            .first()
        )

    @staticmethod
    def get_all(
        db: Session
    ) -> list[Appointment]:

        return (
            db.query(Appointment)
            .order_by(
                Appointment.appointment_date
            )
            .all()
        )

    @staticmethod
    def get_by_doctor_date_slot(
        db: Session,
        doctor_id: int,
        appointment_date: date,
        time_slot: str
    ) -> Appointment | None:

        return (
            db.query(Appointment)
            .filter(
                Appointment.doctor_id == doctor_id,
                Appointment.appointment_date == appointment_date,
                Appointment.time_slot == time_slot,
                Appointment.status != "CANCELLED"
            )
            .first()
        )

    @staticmethod
    def get_by_date(
        db: Session,
        appointment_date: date
    ) -> list[Appointment]:

        return (
            db.query(Appointment)
            .filter(
                Appointment.appointment_date == appointment_date
            )
            .order_by(
                Appointment.time_slot
            )
            .all()
        )

    @staticmethod
    def update(
        db: Session,
        appointment: Appointment
    ) -> Appointment:

        db.commit()
        db.refresh(appointment)

        return appointment

    @staticmethod
    def delete(
        db: Session,
        appointment: Appointment
    ) -> None:

        appointment.status = "CANCELLED"

        db.commit()

    @staticmethod
    def search(
        db: Session,
        patient_name: str | None = None,
        doctor_name: str | None = None,
        appointment_number: str | None = None,
        status: str | None = None,
        appointment_date: date | None = None
    ) -> list[Appointment]:

        query = (
            db.query(Appointment)
            .join(Appointment.patient)
            .join(Appointment.doctor)
        )

        # Search by patient name
        if patient_name:
            query = query.filter(
                Patient.full_name.ilike(
                    f"%{patient_name}%"
                )
            )

        # Search by doctor name
        if doctor_name:
            query = query.filter(
                Doctor.full_name.ilike(
                    f"%{doctor_name}%"
                )
            )

        # Search by appointment number
        if appointment_number:
            query = query.filter(
                Appointment.appointment_number.ilike(
                    f"%{appointment_number}%"
                )
            )

        # Filter by appointment status
        if status:
            query = query.filter(
                Appointment.status == status.upper()
            )

        # Filter by appointment date
        if appointment_date:
            query = query.filter(
                Appointment.appointment_date == appointment_date
            )

        return (
            query
            .order_by(
                Appointment.appointment_date
            )
            .all()
        )