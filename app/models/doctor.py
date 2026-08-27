from sqlalchemy import Boolean, Column, Float, Integer, String, Text

from app.database.database import Base


class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, index=True)

    full_name = Column(String(100), nullable=False)

    specialization = Column(String(100), nullable=False)

    qualification = Column(String(150), nullable=False)

    phone_number = Column(String(20), nullable=False)

    email = Column(String(150), unique=True, nullable=False, index=True)

    consultation_fee = Column(Float, nullable=False)

    available_timings = Column(Text, nullable=True)

    is_active = Column(Boolean, default=True, nullable=False)