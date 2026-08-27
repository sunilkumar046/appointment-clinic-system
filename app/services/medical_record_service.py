import os
import uuid

from fastapi import UploadFile
from sqlalchemy.orm import Session

from app.models.medical_record import MedicalRecord
from app.repositories.medical_record_repository import (
    MedicalRecordRepository
)
from app.repositories.patient_repository import PatientRepository


class MedicalRecordService:

    ALLOWED_FILE_TYPES = {
        "application/pdf",
        "image/jpeg",
        "image/png"
    }

    UPLOAD_DIRECTORY = "uploads/medical_records"

    @staticmethod
    def upload_record(
        db: Session,
        patient_id: int,
        file: UploadFile
    ) -> MedicalRecord:

        # 1. Check patient
        patient = PatientRepository.get_by_id(
            db,
            patient_id
        )

        if not patient or not patient.is_active:
            raise ValueError("Patient not found")

        # 2. Validate file type
        if file.content_type not in (
            MedicalRecordService.ALLOWED_FILE_TYPES
        ):
            raise ValueError(
                "Only PDF, JPG and PNG files are allowed"
            )

        # 3. Validate filename
        if not file.filename:
            raise ValueError(
                "File name is required"
            )

        # 4. Create upload directory
        os.makedirs(
            MedicalRecordService.UPLOAD_DIRECTORY,
            exist_ok=True
        )

        # 5. Get file extension
        extension = os.path.splitext(
            file.filename
        )[1].lower()

        # 6. Generate unique filename
        unique_filename = (
            f"{uuid.uuid4()}{extension}"
        )

        file_path = os.path.join(
            MedicalRecordService.UPLOAD_DIRECTORY,
            unique_filename
        )

        # 7. Save uploaded file
        with open(file_path, "wb") as buffer:
            buffer.write(file.file.read())

        # 8. Create database record
        medical_record = MedicalRecord(
            patient_id=patient_id,
            file_name=file.filename,
            file_path=file_path,
            file_type=file.content_type
        )

        # 9. Save database record
        return MedicalRecordRepository.create(
            db,
            medical_record
        )

    @staticmethod
    def get_patient_records(
        db: Session,
        patient_id: int
    ) -> list[MedicalRecord]:

        # Check patient
        patient = PatientRepository.get_by_id(
            db,
            patient_id
        )

        if not patient:
            raise ValueError("Patient not found")

        return MedicalRecordRepository.get_by_patient_id(
            db,
            patient_id
        )