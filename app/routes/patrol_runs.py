from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from core.auth import login_required
from database.connection import SessionLocal

from services.patrol_run_service import PatrolRunService
from services.guard_service import GuardService
from services.patrol_template_service import PatrolTemplateService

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
     PatrolRunService.create(
    db,
    {
        "patrol_template_id": patrol_template_id,
        "guard_id": guard_id,
        "status": "Running",
        "started_at": None,
        "completed_at": None,
    },
)

    finally:
        db.close()

    return RedirectResponse(
        url="/patrol-runs",
        status_code=303,
    )