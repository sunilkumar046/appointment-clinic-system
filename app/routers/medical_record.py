from fastapi import (
    APIRouter,
    Depends,
    File,
    HTTPException,
    UploadFile,
)
from sqlalchemy.orm import Session

from app.core.security import require_role
from app.database.database import get_db
from app.models.user import User
from app.schemas.medical_record import MedicalRecordResponse
from app.services.medical_record_service import MedicalRecordService


router = APIRouter(
    prefix="/medical-records",
    tags=["Medical Records"]
)


@router.post(
    "/upload",
    response_model=MedicalRecordResponse
)
def upload_medical_record(
    patient_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_role(
            "ADMIN",
            "DOCTOR"
        )
    )
):
    try:
        return MedicalRecordService.upload_record(
            db=db,
            patient_id=patient_id,
            file=file
        )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.get(
    "/{patient_id}",
    response_model=list[MedicalRecordResponse]
)
def get_patient_medical_records(
    patient_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_role(
            "ADMIN",
            "DOCTOR"
        )
    )
):
    try:
        return MedicalRecordService.get_patient_records(
            db=db,
            patient_id=patient_id
        )

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )