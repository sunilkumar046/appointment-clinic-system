from datetime import date

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.patient import Patient
from app.models.doctor import Doctor
from app.models.appointment import Appointment


class ReportRepository:

    @staticmethod
    def get_total_patients(
        db: Session
    ) -> int:

        return (
            db.query(Patient)
            .filter(
                Patient.is_active == True
            )
            .count()
        )

    @staticmethod
    def get_total_doctors(
        db: Session
    ) -> int:

        return (
            db.query(Doctor)
            .filter(
                Doctor.is_active == True
            )
            .count()
        )

    @staticmethod
    def get_total_appointments(
        db: Session
    ) -> int:

        return (
            db.query(Appointment)
            .count()
        )

    @staticmethod
    def get_todays_appointments(
        db: Session
    ) -> int:

        return (
            db.query(Appointment)
            .filter(
                Appointment.appointment_date == date.today(),
                Appointment.status != "CANCELLED"
            )
            .count()
        )

    @staticmethod
    def get_upcoming_appointments(
        db: Session
    ) -> int:

        return (
            db.query(Appointment)
            .filter(
                Appointment.appointment_date > date.today(),
                Appointment.status == "SCHEDULED"
            )
            .count()
        )

    @staticmethod
    def get_completed_appointments(
        db: Session
    ) -> int:

        return (
            db.query(Appointment)
            .filter(
                Appointment.status == "COMPLETED"
            )
            .count()
        )

    @staticmethod
    def get_cancelled_appointments(
        db: Session
    ) -> int:

        return (
            db.query(Appointment)
            .filter(
                Appointment.status == "CANCELLED"
            )
            .count()
        )

    @staticmethod
    def get_most_visited_doctor(
        db: Session
    ):

        result = (
            db.query(
                Doctor.id,
                Doctor.full_name,
                func.count(
                    Appointment.id
                ).label(
                    "appointment_count"
                )
            )
            .join(
                Appointment,
                Appointment.doctor_id == Doctor.id
            )
            .filter(
                Appointment.status == "COMPLETED"
            )
            .group_by(
                Doctor.id,
                Doctor.full_name
            )
            .order_by(
                func.count(
                    Appointment.id
                ).desc()
            )
            .first()
        )

        if not result:
            return None

        return {
            "doctor_id": result.id,
            "doctor_name": result.full_name,
            "completed_appointments":
                result.appointment_count
        }

    @staticmethod
    def get_average_daily_appointments(
        db: Session
    ) -> float:

        result = (
            db.query(
                func.count(
                    Appointment.id
                ).label(
                    "appointment_count"
                )
            )
            .group_by(
                Appointment.appointment_date
            )
            .all()
        )

        if not result:
            return 0.0

        total_appointments = sum(
            row.appointment_count
            for row in result
        )

        number_of_days = len(result)

        return round(
            total_appointments / number_of_days,
            2
        )

    @staticmethod
    def get_dashboard(
        db: Session
    ) -> dict:

        return {
            "total_patients":
                ReportRepository.get_total_patients(db),

            "total_doctors":
                ReportRepository.get_total_doctors(db),

            "total_appointments":
                ReportRepository.get_total_appointments(db),

            "todays_appointments":
                ReportRepository.get_todays_appointments(db),

            "upcoming_appointments":
                ReportRepository.get_upcoming_appointments(db),

            "completed_appointments":
                ReportRepository.get_completed_appointments(db),

            "cancelled_appointments":
                ReportRepository.get_cancelled_appointments(db),

            "most_visited_doctor":
                ReportRepository.get_most_visited_doctor(db),

            "average_daily_appointments":
                ReportRepository.get_average_daily_appointments(db)
        }

    @staticmethod
    def get_appointment_report(
        db: Session
    ) -> dict:

        return {
            "total":
                ReportRepository.get_total_appointments(db),

            "today":
                ReportRepository.get_todays_appointments(db),

            "upcoming":
                ReportRepository.get_upcoming_appointments(db),

            "completed":
                ReportRepository.get_completed_appointments(db),

            "cancelled":
                ReportRepository.get_cancelled_appointments(db)
        }

    @staticmethod
    def get_doctor_report(
        db: Session
    ) -> dict:

        return {
            "total_doctors":
                ReportRepository.get_total_doctors(db),

            "most_visited_doctor":
                ReportRepository.get_most_visited_doctor(db)
        }