from datetime import date

from sqlalchemy.orm import Session

from app.models.appointment import Appointment
from app.repositories.appointment_repository import AppointmentRepository
from app.repositories.doctor_repository import DoctorRepository
from app.repositories.patient_repository import PatientRepository
from app.schemas.appointment import (
    AppointmentCreate,
    AppointmentUpdate,
)


class AppointmentService:

    @staticmethod
    def create_appointment(
        db: Session,
        appointment_data: AppointmentCreate
    ) -> Appointment:

        # 1. Check patient
        patient = PatientRepository.get_by_id(
            db,
            appointment_data.patient_id
        )

        if not patient or not patient.is_active:
            raise ValueError("Patient not found")

        # 2. Check doctor
        doctor = DoctorRepository.get_by_id(
            db,
            appointment_data.doctor_id
        )

        if not doctor or not doctor.is_active:
            raise ValueError("Doctor not found")

        # 3. Don't allow appointments in the past
        if appointment_data.appointment_date < date.today():
            raise ValueError(
                "Appointment date cannot be in the past"
            )

        # 4. Check double booking
        existing_appointment = (
            AppointmentRepository.get_by_doctor_date_slot(
                db,
                appointment_data.doctor_id,
                appointment_data.appointment_date,
                appointment_data.time_slot
            )
        )

        if existing_appointment:
            raise ValueError(
                "Doctor is already booked for this time slot"
            )

        # 5. Generate appointment number
        appointment_number = (
            AppointmentService.generate_appointment_number(db)
        )

        # 6. Create appointment
        appointment = Appointment(
            appointment_number=appointment_number,
            patient_id=appointment_data.patient_id,
            doctor_id=appointment_data.doctor_id,
            appointment_date=appointment_data.appointment_date,
            time_slot=appointment_data.time_slot,
            reason_for_visit=appointment_data.reason_for_visit,
            status="SCHEDULED"
        )

        return AppointmentRepository.create(
            db,
            appointment
        )

    @staticmethod
    def generate_appointment_number(
        db: Session
    ) -> str:

        last_appointment = (
            AppointmentRepository.get_all(db)
        )

        next_number = len(last_appointment) + 1

        return (
            f"APT-{date.today().strftime('%Y%m%d')}-"
            f"{next_number:04d}"
        )

    @staticmethod
    def get_appointment(
        db: Session,
        appointment_id: int
    ) -> Appointment:

        appointment = AppointmentRepository.get_by_id(
            db,
            appointment_id
        )

        if not appointment:
            raise ValueError("Appointment not found")

        return appointment

    @staticmethod
    def get_appointments(
        db: Session
    ) -> list[Appointment]:

        return AppointmentRepository.get_all(db)

    @staticmethod
    def search_appointments(
        db: Session,
        patient_name: str | None = None,
        doctor_name: str | None = None,
        appointment_number: str | None = None,
        status: str | None = None,
        appointment_date: date | None = None
    ) -> list[Appointment]:

        return AppointmentRepository.search(
            db,
            patient_name,
            doctor_name,
            appointment_number,
            status,
            appointment_date
        )

    @staticmethod
    def update_appointment(
        db: Session,
        appointment_id: int,
        appointment_data: AppointmentUpdate
    ) -> Appointment:

        appointment = AppointmentRepository.get_by_id(
            db,
            appointment_id
        )

        if not appointment:
            raise ValueError("Appointment not found")

        if appointment.status == "CANCELLED":
            raise ValueError(
                "Cancelled appointment cannot be updated"
            )

        update_data = appointment_data.model_dump(
            exclude_unset=True
        )

        # Check double booking when rescheduling
        new_doctor_id = appointment.doctor_id
        new_date = appointment.appointment_date
        new_time_slot = appointment.time_slot

        if "appointment_date" in update_data:
            new_date = update_data["appointment_date"]

        if "time_slot" in update_data:
            new_time_slot = update_data["time_slot"]

        existing_appointment = (
            AppointmentRepository.get_by_doctor_date_slot(
                db,
                new_doctor_id,
                new_date,
                new_time_slot
            )
        )

        if (
            existing_appointment
            and existing_appointment.id != appointment.id
        ):
            raise ValueError(
                "Doctor is already booked for this time slot"
            )

        for field, value in update_data.items():
            setattr(appointment, field, value)

        return AppointmentRepository.update(
            db,
            appointment
        )

    @staticmethod
    def cancel_appointment(
        db: Session,
        appointment_id: int
    ) -> Appointment:

        appointment = AppointmentRepository.get_by_id(
            db,
            appointment_id
        )

        if not appointment:
            raise ValueError("Appointment not found")

        if appointment.status == "COMPLETED":
            raise ValueError(
                "Completed appointment cannot be cancelled"
            )

        appointment.status = "CANCELLED"

        return AppointmentRepository.update(
            db,
            appointment
        )

    @staticmethod
    def complete_appointment(
        db: Session,
        appointment_id: int
    ) -> Appointment:

        appointment = AppointmentRepository.get_by_id(
            db,
            appointment_id
        )

        if not appointment:
            raise ValueError("Appointment not found")

        if appointment.status == "CANCELLED":
            raise ValueError(
                "Cancelled appointment cannot be completed"
            )

        if appointment.status == "COMPLETED":
            raise ValueError(
                "Appointment is already completed"
            )

        appointment.status = "COMPLETED"

        return AppointmentRepository.update(
            db,
            appointment
        )