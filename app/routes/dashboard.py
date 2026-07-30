from datetime import datetime, time

from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

from core.auth import login_required, require_role
from database.connection import SessionLocal

from models.guard import Guard
from models.company import Company
from models.checkpoint import Checkpoint
from models.device import Device
from models.patrol_log import PatrolLog
from services.dashboard_service import DashboardService

from services.patrol_run_service import PatrolRunService

router = APIRouter(tags=["Dashboard"])

templates = Jinja2Templates(directory="templates")


@router.get("/")
def dashboard(request: Request):

    auth = login_required(request)
    if auth:
        return auth

    require_role(request, ["super_admin", "admin", "manager"])

    db = SessionLocal()

    try:
        data = DashboardService.get_dashboard_data(db)
        return templates.TemplateResponse(
            "dashboard/index.html",
            {
                "request": request,
                "APP_NAME": "GuardTour Enterprise",
                "username": request.session["username"],
                **data,
            },
        )

    finally:
        db.close()
@router.get("/dashboard-v2")
def dashboard_v2(request: Request):

    auth = login_required(request)
    if auth:
        return auth

    require_role(request, ["super_admin", "admin", "manager"])

    db = SessionLocal()

    try:
        data = DashboardService.get_dashboard_data(db)
        return templates.TemplateResponse(
            "dashboard/index_v2.html",
            {
                "request": request,
                "APP_NAME": "GuardTour Enterprise",
                "username": request.session["username"],
                **data,
            },
        )
    
    finally:
        db.close()