from datetime import date, timedelta

from sqlalchemy.orm import Session

from app.repositories.appointment_repository import AppointmentRepository
from app.services.notification_service import NotificationService


class ReminderService:

    @staticmethod
    def send_tomorrow_reminders(
        db: Session
    ) -> None:

        tomorrow = date.today() + timedelta(days=1)

        appointments = (
            AppointmentRepository.get_by_date(
                db,
                tomorrow
            )
        )

        for appointment in appointments:

            # Don't send reminders for cancelled appointments
            if appointment.status == "CANCELLED":
                continue

            NotificationService.send_appointment_reminder(
                appointment.patient.phone_number,
                appointment.doctor.full_name,
                appointment.appointment_date,
                appointment.time_slot
            )