from datetime import datetime

from fastapi import APIRouter, Request, Form, HTTPException
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from core.auth import login_required
from database.connection import SessionLocal

from services.patrol_run_service import PatrolRunService
from services.guard_service import GuardService
from services.patrol_template_service import PatrolTemplateService
from services.patrol_template_detail_service import PatrolTemplateDetailService
from services.patrol_log_service import PatrolLogService

router = APIRouter(
    prefix="/patrol-runs",
    tags=["Patrol Runs"],
)

templates = Jinja2Templates(directory="templates")


@router.get("")
def patrol_runs(request: Request):

    auth = login_required(request)
    if auth:
        return auth

    db = SessionLocal()

    try:

        runs = PatrolRunService.get_all(db)
        guards = GuardService.get_all(db)
        patrols = PatrolTemplateService.get_all(db)

        return templates.TemplateResponse(
            "patrol_runs/index.html",
            {
                "request": request,
                "runs": runs,
                "guards": guards,
                "patrols": patrols,
                "username": request.session["username"],
                "APP_NAME": "GuardTour Enterprise",
                "error": request.query_params.get("error"),
            },
        )

    finally:
        db.close()


@router.post("/create")
def create_patrol_run(
    patrol_template_id: int = Form(...),
    guard_id: int = Form(...),
):

    db = SessionLocal()

    try:

        try:

            run = PatrolRunService.create(
                db,
                {
                    "patrol_template_id": patrol_template_id,
                    "guard_id": guard_id,
                    "status": "Running",
                    "started_at": datetime.utcnow(),
                },
            )

        except ValueError:

            return RedirectResponse(
                url="/patrol-runs?error=running",
                status_code=303,
            )

        details = PatrolTemplateDetailService.get_by_patrol(
            db,
            patrol_template_id,
        )

        for detail in details:

            PatrolLogService.create(
                db,
                {
                    "patrol_run_id": run.id,
                    "checkpoint_id": detail.checkpoint_id,
                    "sequence_no": detail.sequence_no,
                },
            )

    finally:
        db.close()

    return RedirectResponse(
        url="/patrol-runs",
        status_code=303,
    )


@router.get("/{run_id}")
def patrol_run_details(
    run_id: int,
    request: Request,
):

    auth = login_required(request)
    if auth:
        return auth

    db = SessionLocal()

    try:

        run = PatrolRunService.get(db, run_id)

        if not run:
            raise HTTPException(status_code=404)

        logs = PatrolLogService.get_by_run(db, run_id)

        completed = sum(
            1 for log in logs
            if log.scan_time is not None
        )

        total = len(logs)

        progress = (
            int((completed / total) * 100)
            if total
            else 0
        )

        elapsed = datetime.utcnow() - run.created_at

        hours, remainder = divmod(
            int(elapsed.total_seconds()),
            3600,
        )

        minutes, seconds = divmod(
            remainder,
            60,
        )

        elapsed_text = f"{hours:02}:{minutes:02}:{seconds:02}"

        next_checkpoint = None

        for log in logs:
            if log.scan_time is None:
                next_checkpoint = log
                break

        return templates.TemplateResponse(
            "patrol_runs/details.html",
            {
                "request": request,
                "run": run,
                "logs": logs,
                "completed": completed,
                "total": total,
                "progress": progress,
                "elapsed": elapsed_text,
                "next_checkpoint": next_checkpoint,
                "username": request.session["username"],
                "APP_NAME": "GuardTour Enterprise",
            },
        )

    finally:
        db.close()

@router.post("/{run_id}/complete")
def complete_patrol(
    request: Request,
    run_id: int,
):

    auth = login_required(request)
    if auth:
        return auth

    db = SessionLocal()

    try:

        run = PatrolRunService.get(
            db,
            run_id,
        )

        if not run:
            raise HTTPException(status_code=404)

        PatrolRunService.complete(
            db,
            run,
        )

        return RedirectResponse(
            "/patrol-runs",
            status_code=303,
        )

    finally:
        db.close() 