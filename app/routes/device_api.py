from datetime import datetime

from fastapi import APIRouter
from database.connection import SessionLocal
from models.device import Device

router = APIRouter(
    prefix="/api/device",
    tags=["Device API"],
)

@router.post("/heartbeat")
def heartbeat(
    device_code: str,
    battery: int,
    latitude: float,
    longitude: float,
):

    db = SessionLocal()

    try:

        device = (
            db.query(Device)
            .filter(Device.device_code == device_code)
            .first()
        )

        if not device:
            return {"success": False}

        device.battery = battery
        device.latitude = latitude
        device.longitude = longitude
        device.last_seen = datetime.utcnow()
        device.is_online = True

        db.commit()

        return {"success": True}

    finally:
        db.close()