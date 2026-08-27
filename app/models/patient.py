from sqlalchemy import Boolean, Column, Integer, String, Text

from app.database.database import Base


class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)

    full_name = Column(String(100), nullable=False)

    age = Column(Integer, nullable=False)

    gender = Column(String(20), nullable=False)

    phone_number = Column(String(20), nullable=False)

    address = Column(Text, nullable=False)

    blood_group = Column(String(5), nullable=True)

    emergency_contact = Column(String(20), nullable=False)

    is_active = Column(Boolean, default=True, nullable=False)