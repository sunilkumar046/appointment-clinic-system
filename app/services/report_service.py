from sqlalchemy.orm import Session

from app.repositories.report_repository import ReportRepository


class ReportService:

    @staticmethod
    def get_dashboard(db: Session) -> dict:

        most_visited_doctor = (
            ReportRepository.get_most_visited_doctor(db)
        )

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
                most_visited_doctor,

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