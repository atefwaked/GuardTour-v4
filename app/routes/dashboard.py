from datetime import datetime, time

from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

from core.auth import login_required, require_role
from database.connection import SessionLocal

from models.guard import Guard
from models.company import Company
from models.checkpoint import Checkpoint
from models.patrol_run import PatrolRun
from models.patrol_log import PatrolLog
from models.device import Device


router = APIRouter(tags=["Dashboard"])

templates = Jinja2Templates(directory="templates")


@router.get("/")
def dashboard(request: Request):

    auth = login_required(request)
    if auth:
        return auth

    require_role(request, ["admin", "manager"])

    db = SessionLocal()

    try:

        today_start = datetime.combine(
            datetime.today().date(),
            time.min,
        )

        total_guards = db.query(Guard).count()

        active_guards = (
            db.query(Guard)
            .filter(Guard.is_active == True)
            .count()
        )

        total_companies = db.query(Company).count()

        total_checkpoints = db.query(Checkpoint).count()

        running_patrols = (
            db.query(PatrolRun)
            .filter(PatrolRun.status == "Running")
            .count()
        )

        completed_today = (
            db.query(PatrolRun)
            .filter(
                PatrolRun.status == "Completed",
                PatrolRun.completed_at.is_not(None),
                PatrolRun.completed_at >= today_start,
            )
            .count()
        )

        online_devices = (
            db.query(Device)
            .filter(Device.is_online == True)
            .count()
        )

        low_battery = (
            db.query(Device)
            .filter(Device.battery <= 20)
            .count()
        )

        active_runs = (
            db.query(PatrolRun)
            .filter(PatrolRun.status == "Running")
            .order_by(PatrolRun.id.desc())
            .all()
        )

        dashboard_runs = []

        for run in active_runs:

            total = (
                db.query(PatrolLog)
                .filter(
                    PatrolLog.patrol_run_id == run.id
                )
                .count()
            )

            completed = (
                db.query(PatrolLog)
                .filter(
                    PatrolLog.patrol_run_id == run.id,
                    PatrolLog.scan_time.is_not(None),
                )
                .count()
            )

            next_log = (
                db.query(PatrolLog)
                .filter(
                    PatrolLog.patrol_run_id == run.id,
                    PatrolLog.scan_time.is_(None),
                )
                .order_by(PatrolLog.sequence_no.asc())
                .first()
            )

            dashboard_runs.append(
                {
                    "run": run,
                    "completed": completed,
                    "total": total,
                    "next": next_log,
                }
            )

        return templates.TemplateResponse(
            "dashboard/index.html",
            {
                "request": request,
                "APP_NAME": "GuardTour Enterprise",
                "username": request.session["username"],

                "total_guards": total_guards,
                "active_guards": active_guards,

                "total_companies": total_companies,
                "total_checkpoints": total_checkpoints,

                "running_patrols": running_patrols,
                "completed_today": completed_today,

                "online_devices": online_devices,
                "low_battery": low_battery,

                "dashboard_runs": dashboard_runs,
            },
        )

    finally:
        db.close()