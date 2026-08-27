from pydantic import BaseModel


class DashboardResponse(BaseModel):

    total_patients: int

    total_doctors: int

    total_appointments: int

    todays_appointments: int

    upcoming_appointments: int

    completed_appointments: int

    cancelled_appointments: int