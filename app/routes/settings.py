from pathlib import Path
import os

from fastapi import APIRouter, Depends, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from core.version import *
from database.connection import get_db
from models.backup import Backup
from schemas.system_settings import SystemSettingsUpdate
from services.backup_history_service import BackupHistoryService
from services.backup_service import BackupService
from services.restore_service import RestoreService
from services.system_settings_service import SystemSettingsService
from services.full_backup_service import FullBackupService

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

            # License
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


@router.post("/settings/backup/create")
def create_backup(
    db: Session = Depends(get_db)
):
    backup = BackupService.create_database_backup(db)

    return {
        "success": True,
        "message": "Backup created successfully.",
        "file": backup.file_name,
    }


@router.get("/settings/backup/history")
def backup_history(
    db: Session = Depends(get_db)
):
    backups = BackupHistoryService.get_backups(db)

    return [
        {
            "id": b.id,
            "file_name": b.file_name,
            "backup_type": b.backup_type,
            "file_size": b.file_size,
            "status": b.status,
            "created_at": b.created_at.strftime("%Y-%m-%d %H:%M:%S"),
        }
        for b in backups
    ]


@router.get("/settings/backup/download/{backup_id}")
def download_backup(
    backup_id: int,
    db: Session = Depends(get_db)
):
    backup = (
        db.query(Backup)
        .filter(Backup.id == backup_id)
        .first()
    )

    if not backup:
        return JSONResponse(
            status_code=404,
            content={
                "success": False,
                "message": "Backup not found"
            }
        )

    path = Path(backup.backup_path)

    if not path.exists():
        return JSONResponse(
            status_code=404,
            content={
                "success": False,
                "message": "File not found"
            }
        )

    return FileResponse(
        path=str(path),
        filename=backup.file_name,
        media_type="application/octet-stream",
    )


@router.delete("/settings/backup/delete/{backup_id}")
def delete_backup(
    backup_id: int,
    db: Session = Depends(get_db)
):
    backup = (
        db.query(Backup)
        .filter(Backup.id == backup_id)
        .first()
    )

    if not backup:
        return JSONResponse(
            status_code=404,
            content={
                "success": False,
                "message": "Backup not found"
            }
        )

    try:
        if os.path.exists(backup.backup_path):
            os.remove(backup.backup_path)

        db.delete(backup)
        db.commit()

        return {
            "success": True,
            "message": "Backup deleted successfully"
        }

    except Exception:
        db.rollback()
        raise


@router.post("/settings/backup/restore/{backup_id}")
def restore_backup(
    backup_id: int,
    db: Session = Depends(get_db)
):
    return JSONResponse(
        RestoreService.restore(db, backup_id)
    )
@router.post("/settings/backup/full")
def create_full_backup(
    db: Session = Depends(get_db)
):

    backup = FullBackupService.create_full_backup(db)

    return {
        "success": True,
        "message": "Full system backup created successfully.",
        "file": backup.file_name,
    }