from fastapi import APIRouter, Request, Depends
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from core.version import *
from database.connection import get_db
from services.system_settings_service import SystemSettingsService
from fastapi.responses import JSONResponse
from schemas.system_settings import SystemSettingsUpdate

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/settings")
def settings(
    request: Request,
    db: Session = Depends(get_db),
):

    settings = SystemSettingsService.get_all(db)

    return templates.TemplateResponse(
        "settings/index.html",
        {
            "request": request,

            # Product
            "product_name": PRODUCT_NAME,
            "version": VERSION,
            "build": BUILD,

            # Company
            "company_name": settings.get("company_name", ""),
            "company_address": settings.get("company_address", ""),
            "company_phone": settings.get("company_phone", ""),
            "company_email": settings.get("company_email", ""),
            "company_website": settings.get("company_website", ""),
            "company_logo": settings.get("company_logo", ""),

            # Localization
            "timezone": settings.get("timezone", "Africa/Cairo"),
            "language": settings.get("language", "en"),
            "date_format": settings.get("date_format", "%Y-%m-%d"),
            "time_format": settings.get("time_format", "%H:%M"),

            # Maps
            "map_provider": settings.get("map_provider", "OpenStreetMap"),
            "default_latitude": settings.get("default_latitude", ""),
            "default_longitude": settings.get("default_longitude", ""),
            "default_zoom": settings.get("default_zoom", "15"),

            # Security
            "maintenance_mode": settings.get("maintenance_mode", "false"),

            # License (مؤقتًا)
            "license_status": "Active",
            "customer_name": "K.S.A ELTHOLATHIA",
            "license_key": "XXXX-XXXX-XXXX-XXXX",
        },
    )
@router.post("/settings/save")
def save_settings(
    data: SystemSettingsUpdate,
    db: Session = Depends(get_db),
):

    values = {
        "company_name": data.company_name,
        "company_address": data.company_address,
        "company_phone": data.company_phone,
        "company_email": data.company_email,
        "company_website": data.company_website,

        "language": data.language,
        "timezone": data.timezone,
        "date_format": data.date_format,
        "time_format": data.time_format,

        "map_provider": data.map_provider,
        "default_latitude": data.default_latitude,
        "default_longitude": data.default_longitude,
        "default_zoom": data.default_zoom,

        "maintenance_mode": "true" if data.maintenance_mode else "false",
    }

    SystemSettingsService.update_many(db, values)

    return JSONResponse(
        {
            "success": True,
            "message": "Settings saved successfully."
        }
    )