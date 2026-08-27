from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.core.security import require_role, get_current_user
from app.models.user import User

from app.schemas.prescription import (
    PrescriptionCreate,
    PrescriptionResponse,
    PrescriptionUpdate,
)

from app.services.prescription_service import (
    PrescriptionService
)


router = APIRouter(
    prefix="/prescriptions",
    tags=["Prescriptions"]
)


@router.post(
    "",
    response_model=PrescriptionResponse,
    status_code=status.HTTP_201_CREATED
)
def create_prescription(
    prescription_data: PrescriptionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_role("DOCTOR")
    )
):

    try:
        return PrescriptionService.create_prescription(
            db=db,
            prescription_data=prescription_data,
            doctor_email=current_user.email
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.get(
    "",
    response_model=list[PrescriptionResponse]
)
def get_prescriptions(
    patient_id: int | None = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    return PrescriptionService.get_prescriptions(
        db=db,
        patient_id=patient_id
    )


@router.get(
    "/{prescription_id}",
    response_model=PrescriptionResponse
)
def get_prescription(
    prescription_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    try:
        return PrescriptionService.get_prescription(
            db=db,
            prescription_id=prescription_id
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )


@router.put(
    "/{prescription_id}",
    response_model=PrescriptionResponse
)
def update_prescription(
    prescription_id: int,
    prescription_data: PrescriptionUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_role("DOCTOR")
    )
):

    try:
        return PrescriptionService.update_prescription(
            db=db,
            prescription_id=prescription_id,
            prescription_data=prescription_data,
            doctor_email=current_user.email
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )