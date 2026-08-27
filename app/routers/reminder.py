from fastapi import (
    APIRouter,
    BackgroundTasks,
    Depends,
)
from sqlalchemy.orm import Session

from app.core.security import require_role
from app.database.database import get_db
from app.models.user import User
from app.repositories.appointment_repository import (
    AppointmentRepository,
)
from app.services.notification_service import (
    NotificationService,
)


router = APIRouter(
    prefix="/reminders",
    tags=["Reminders"]
)


@router.post("/appointments")
def send_appointment_reminders(
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_role("ADMIN")
    )
):
    from datetime import date

    appointments = AppointmentRepository.get_by_date(
        db,
        date.today()
    )

    for appointment in appointments:

        if appointment.status in (
            "CANCELLED",
            "COMPLETED"
        ):
            continue

        background_tasks.add_task(
            NotificationService.send_appointment_reminder,
            appointment.appointment_number,
            appointment.patient_id,
            appointment.doctor.full_name,
            appointment.appointment_date,
            appointment.time_slot
        )

    return {
        "message": "Appointment reminders scheduled",
        "count": len(appointments)
    }