from sqlalchemy.orm import Session

from app.models.doctor import Doctor


class DoctorRepository:

    @staticmethod
    def create(
        db: Session,
        doctor: Doctor
    ) -> Doctor:

        db.add(doctor)
        db.commit()
        db.refresh(doctor)

        return doctor

    @staticmethod
    def get_by_id(
        db: Session,
        doctor_id: int
    ) -> Doctor | None:

        return (
            db.query(Doctor)
            .filter(Doctor.id == doctor_id)
            .first()
        )

    @staticmethod
    def get_by_email(
        db: Session,
        email: str
    ) -> Doctor | None:

        return (
            db.query(Doctor)
            .filter(Doctor.email == email)
            .first()
        )

    @staticmethod
    def get_all(
        db: Session
    ) -> list[Doctor]:

        return (
            db.query(Doctor)
            .filter(Doctor.is_active == True)
            .all()
        )

    @staticmethod
    def search(
        db: Session,
        name: str | None = None,
        specialization: str | None = None
    ) -> list[Doctor]:

        query = (
            db.query(Doctor)
            .filter(Doctor.is_active == True)
        )

        if name:
            query = query.filter(
                Doctor.full_name.ilike(f"%{name}%")
            )

        if specialization:
            query = query.filter(
                Doctor.specialization.ilike(
                    f"%{specialization}%"
                )
            )

        return query.all()

    @staticmethod
    def update(
        db: Session,
        doctor: Doctor
    ) -> Doctor:

        db.commit()
        db.refresh(doctor)

        return doctor

    @staticmethod
    def delete(
        db: Session,
        doctor: Doctor
    ) -> None:

        doctor.is_active = False

        db.commit()