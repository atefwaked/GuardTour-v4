from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from core.auth import login_required
from database.connection import SessionLocal
from services.patrol_template_service import PatrolTemplateService

router = APIRouter(
    prefix="/patrol-templates",
    tags=["Patrol Templates"],
)

templates = Jinja2Templates(directory="templates")


@router.get("")
def patrol_templates(request: Request):

    auth = login_required(request)
    if auth:
        return auth

    db = SessionLocal()

    try:

        patrols = PatrolTemplateService.get_all(db)

        return templates.TemplateResponse(
            "patrol_templates/index.html",
            {
                "request": request,
                "patrols": patrols,
                "username": request.session["username"],
                "APP_NAME": "GuardTour Enterprise",
            },
        )

    finally:
        db.close()


@router.post("/create")
def create_patrol(
    patrol_code: str = Form(...),
    patrol_name: str = Form(...),
    expected_minutes: int = Form(...),
):

    db = SessionLocal()

    try:

        PatrolTemplateService.create(
            db,
            {
                "patrol_code": patrol_code,
                "patrol_name": patrol_name,
                "company_id": None,
                "description": "",
                "expected_minutes": expected_minutes,
                "is_active": True,
            },
        )

    finally:
        db.close()

    return RedirectResponse(
        "/patrol-templates",
        status_code=303,
    )