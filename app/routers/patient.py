from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.security import require_role
from app.database.database import get_db
from app.models.user import User
from app.schemas.patient import (
    PatientCreate,
    PatientResponse,
    PatientUpdate,
)
from app.services.patient_service import PatientService


router = APIRouter(
    prefix="/patients",
    tags=["Patients"]
)


@router.post(
    "",
    response_model=PatientResponse,
    status_code=status.HTTP_201_CREATED
)
def create_patient(
    patient_data: PatientCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_role(
            "ADMIN",
            "RECEPTIONIST"
        )
    )
):
    try:
        return PatientService.create_patient(
            db,
            patient_data
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.get(
    "",
    response_model=list[PatientResponse]
)
def get_patients(
    name: str | None = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_role(
            "ADMIN",
            "RECEPTIONIST",
            "DOCTOR"
        )
    )
):
    if name:
        return PatientService.search_patients(
            db,
            name
        )

    return PatientService.get_patients(db)

@router.get(
    "/search",
    response_model=list[PatientResponse]
)
def search_patients(
    name: str | None = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_role(
            "ADMIN",
            "RECEPTIONIST",
            "DOCTOR"
        )
    )
):
    return PatientService.search_patients(
        db,
        name
    )


@router.get(
    "/{patient_id}",
    response_model=PatientResponse
)
def get_patient(
    patient_id: int,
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
        return PatientService.get_patient(
            db,
            patient_id
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )



@router.put(
    "/{patient_id}",
    response_model=PatientResponse
)
def update_patient(
    patient_id: int,
    patient_data: PatientUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_role(
            "ADMIN",
            "RECEPTIONIST"
        )
    )
):
    try:
        return PatientService.update_patient(
            db,
            patient_id,
            patient_data
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )



@router.delete(
    "/{patient_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_patient(
    patient_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_role("ADMIN")
    )
):
    try:
        PatientService.delete_patient(
            db,
            patient_id
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )