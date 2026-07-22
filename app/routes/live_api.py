from fastapi import APIRouter

from database.connection import SessionLocal

from models.device import Device

from services.live_dashboard_service import LiveDashboardService

router = APIRouter(
    prefix="/api/live",
    tags=["Live API"],
)


@router.get("/dashboard")
def dashboard_live():

    db = SessionLocal()

    try:
        return LiveDashboardService.get_dashboard(db)

    finally:
        db.close()


@router.get("/devices")
def live_devices():

    db = SessionLocal()

    try:

        devices = db.query(Device).all()

        return [

            {
                "device_code": d.device_code,
                "guard": d.guard.full_name if d.guard else None,
                "battery": d.battery,
                "latitude": d.latitude,
                "longitude": d.longitude,
                "online": d.is_online,
                "last_seen": (
                    d.last_seen.isoformat()
                    if d.last_seen
                    else None
                ),
            }

            for d in devices

        ]

    finally:
        db.close()