from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from core.auth import login_required
from database.connection import SessionLocal
from services.checkpoint_service import CheckpointService

router = APIRouter(
    prefix="/checkpoints",
    tags=["Checkpoints"],
)

templates = Jinja2Templates(directory="templates")


@router.get("")
def checkpoints(request: Request):

    auth = login_required(request)

    if auth:
        return auth

    db = SessionLocal()

    try:

        keyword = request.query_params.get("search", "").strip()

        if keyword:
            checkpoints = CheckpointService.search(db, keyword)
        else:
            checkpoints = CheckpointService.get_all(db)

        return templates.TemplateResponse(
            "checkpoints/index.html",
            {
                "request": request,
                "checkpoints": checkpoints,
                "search": keyword,
                "username": request.session["username"],
                "APP_NAME": "GuardTour Enterprise",
            },
        )

    finally:
        db.close()


@router.post("/create")
def create_checkpoint(
    checkpoint_code: str = Form(...),
    checkpoint_name: str = Form(...),
    location: str = Form(""),
):

    db = SessionLocal()

    try:

        CheckpointService.create(
            db,
            {
                "checkpoint_code": checkpoint_code,
                "checkpoint_name": checkpoint_name,
                "company_id": None,
                "location": location,
                "qr_code": "",
                "nfc_uid": "",
                "rfid_uid": "",
                "notes": "",
                "is_active": True,
            },
        )

    finally:
        db.close()

    return RedirectResponse(
        "/checkpoints",
        status_code=303,
    )