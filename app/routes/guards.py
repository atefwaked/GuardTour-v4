from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates
from fastapi import Form
from fastapi.responses import RedirectResponse
from database.connection import SessionLocal
from services.guard_service import GuardService

router = APIRouter(prefix="/guards", tags=["Guards"])

templates = Jinja2Templates(directory="templates")


@router.get("")
def guards(request: Request):

    db = SessionLocal()

    try:

        guards = GuardService.get_all(db)

        return templates.TemplateResponse(
            "guards/index.html",
            {
                "request": request,
                "guards": guards,
                "username": request.session["username"],
                "APP_NAME": "GuardTour Enterprise",
            },
        )

    finally:
        db.close()

@router.post("/create")
def create_guard(

    guard_code: str = Form(...),
    full_name: str = Form(...),
    mobile: str = Form(""),
    company: str = Form(""),

):

    db = SessionLocal()

    try:

        GuardService.create(
            db,
            {
                "guard_code": guard_code,
                "full_name": full_name,
                "mobile": mobile,
                "company": company,
                "branch": "",
                "department": "",
                "shift": "",
                "job_title": "",
                "email": "",
                "national_id": "",
                "photo": "",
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
        "/guards",
        status_code=303,
    )