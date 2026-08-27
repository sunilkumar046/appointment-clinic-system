from fastapi import (
    APIRouter,
    Depends,
)
from sqlalchemy.orm import Session

from app.core.security import require_role
from app.database.database import get_db
from app.models.user import User
from app.services.report_service import ReportService


router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


@router.get("/dashboard")
def dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_role("ADMIN")
    )
):
    return ReportService.get_dashboard(db)


@router.get("/appointments")
def appointment_report(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_role("ADMIN")
    )
):
    return {
        "total":
            ReportService.get_dashboard(db)
            ["total_appointments"],

        "today":
            ReportService.get_dashboard(db)
            ["todays_appointments"],

        "upcoming":
            ReportService.get_dashboard(db)
            ["upcoming_appointments"],

        "completed":
            ReportService.get_dashboard(db)
            ["completed_appointments"],

        "cancelled":
            ReportService.get_dashboard(db)
            ["cancelled_appointments"],
    }


@router.get("/doctors")
def doctor_report(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_role("ADMIN")
    )
):
    dashboard_data = ReportService.get_dashboard(db)

    return {
        "total_doctors":
            dashboard_data["total_doctors"],

        "most_visited_doctor":
            dashboard_data["most_visited_doctor"],

        "average_daily_appointments":
            dashboard_data[
                "average_daily_appointments"
            ]
    }