from fastapi import (
    APIRouter,
    BackgroundTasks,
    Depends,
    HTTPException,
    status,
)
from sqlalchemy.orm import Session

from app.core.security import require_role
from app.database.database import get_db
from app.models.user import User
from app.schemas.appointment import (
    AppointmentCreate,
    AppointmentResponse,
    AppointmentUpdate,
)
from app.services.appointment_service import AppointmentService
from app.services.notification_service import NotificationService


router = APIRouter(
    prefix="/appointments",
    tags=["Appointments"]
)


@router.post(
    "",
    response_model=AppointmentResponse,
    status_code=status.HTTP_201_CREATED
)
def create_appointment(
    appointment_data: AppointmentCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_role(
            "ADMIN",
            "RECEPTIONIST"
        )
    )
):
    try:

        appointment = AppointmentService.create_appointment(
            db,
            appointment_data
        )

        background_tasks.add_task(
            NotificationService.send_appointment_confirmation,
            appointment.appointment_number,
            appointment.patient_id,
            appointment.doctor.full_name,
            appointment.appointment_date,
            appointment.time_slot
        )

        return appointment

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.get(
    "",
    response_model=list[AppointmentResponse]
)
def get_appointments(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_role(
            "ADMIN",
            "DOCTOR",
            "RECEPTIONIST"
        )
    )
):
    return AppointmentService.get_appointments(db)


@router.get(
    "/{appointment_id}",
    response_model=AppointmentResponse
)
def get_appointment(
    appointment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_role(
            "ADMIN",
            "DOCTOR",
            "RECEPTIONIST"
        )
    )
):
    try:
        return AppointmentService.get_appointment(
            db,
            appointment_id
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )


@router.put(
    "/{appointment_id}",
    response_model=AppointmentResponse
)
def update_appointment(
    appointment_id: int,
    appointment_data: AppointmentUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_role(
            "ADMIN",
            "DOCTOR",
            "RECEPTIONIST"
        )
    )
):
    try:
        return AppointmentService.update_appointment(
            db,
            appointment_id,
            appointment_data
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.delete(
    "/{appointment_id}",
    response_model=AppointmentResponse
)
def cancel_appointment(
    appointment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_role(
            "ADMIN",
            "RECEPTIONIST"
        )
    )
):
    try:
        return AppointmentService.cancel_appointment(
            db,
            appointment_id
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.patch(
    "/{appointment_id}/complete",
    response_model=AppointmentResponse
)
def complete_appointment(
    appointment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_role(
            "ADMIN",
            "DOCTOR"
        )
    )
):
    try:
        return AppointmentService.complete_appointment(
            db,
            appointment_id
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )