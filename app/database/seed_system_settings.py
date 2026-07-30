from sqlalchemy.orm import Session
from models.system_setting import SystemSetting

DEFAULT_SETTINGS = {
    "company_name": "GuardTour Enterprise",
    "company_address": "",
    "company_phone": "",
    "company_email": "",
    "company_website": "",
    "company_logo": "",
    "timezone": "Africa/Cairo",
    "language": "en",
    "date_format": "%Y-%m-%d",
    "time_format": "%H:%M",
    "map_provider": "OpenStreetMap",
    "default_latitude": "30.0444",
    "default_longitude": "31.2357",
    "default_zoom": "15",
    "maintenance_mode": "false",
}


def seed_system_settings(db: Session):
    for key, value in DEFAULT_SETTINGS.items():
        exists = (
            db.query(SystemSetting).filter(SystemSetting.setting_key == key).first()
        )

        if not exists:
            db.add(
                SystemSetting(
                    setting_key=key,
                    setting_value=value,
                )
            )

    db.commit()
