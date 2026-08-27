from fastapi import FastAPI

from app.core.config import settings
from app.routers.auth import router as auth_router
from app.routers.doctor import router as doctor_router
from app.routers.patient import router as patient_router
from app.routers.appointment import router as appointment_router
from app.routers.prescription import router as prescription_router
from app.routers.medical_record import router as medical_record_router
from app.routers.reminder import router as reminder_router
from app.routers.report import router as report_router
from app.routers.reminder import router as reminder_router

app = FastAPI(
    title="Appointment Booking & Clinic Management System",
    version="1.0.0",
)


app.include_router(auth_router)
app.include_router(doctor_router)
app.include_router(patient_router)
app.include_router(appointment_router)
app.include_router(prescription_router)
app.include_router(medical_record_router)
app.include_router(reminder_router)
app.include_router(report_router)
app.include_router(reminder_router)
@app.get("/")
def root():
    return {
        "message": "Clinic Management API is running",
        "database_configured": bool(settings.DATABASE_URL),
    }


from fastapi import Depends

from app.core.security import get_current_user


@app.get("/test-auth")
def test_auth(
    current_user=Depends(get_current_user)
):
    return {
        "message": "Authentication successful",
        "user_id": current_user.id,
        "email": current_user.email,
        "role": current_user.role
    }