import logging


logger = logging.getLogger(__name__)


class NotificationService:

    @staticmethod
    def send_appointment_confirmation(
        appointment_number: str,
        patient_id: int,
        doctor_name: str,
        appointment_date,
        time_slot: str
    ) -> None:

        message = (
            f"Appointment Confirmation | "
            f"Appointment: {appointment_number} | "
            f"Patient ID: {patient_id} | "
            f"Doctor: {doctor_name} | "
            f"Date: {appointment_date} | "
            f"Time: {time_slot}"
        )

        logger.info(message)

        # In production:
        # Send email/SMS using an external notification provider.
        print(f"NOTIFICATION: {message}")

    @staticmethod
    def send_appointment_reminder(
        appointment_number: str,
        patient_id: int,
        doctor_name: str,
        appointment_date,
        time_slot: str
    ) -> None:

        message = (
            f"Appointment Reminder | "
            f"Appointment: {appointment_number} | "
            f"Patient ID: {patient_id} | "
            f"Doctor: {doctor_name} | "
            f"Date: {appointment_date} | "
            f"Time: {time_slot}"
        )

        logger.info(message)

        print(f"REMINDER: {message}")

    @staticmethod
    def send_prescription_notification(
        patient_id: int,
        prescription_id: int
    ) -> None:

        message = (
            f"Prescription created | "
            f"Patient ID: {patient_id} | "
            f"Prescription ID: {prescription_id}"
        )

        logger.info(message)

        print(f"PRESCRIPTION NOTIFICATION: {message}")