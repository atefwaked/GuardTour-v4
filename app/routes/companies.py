from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from core.auth import login_required
from database.connection import SessionLocal
from services.company_service import CompanyService

router = APIRouter(
    prefix="/companies",
    tags=["Companies"],
)

templates = Jinja2Templates(directory="templates")


@router.get("")
def companies(request: Request):

    auth = login_required(request)

    if auth:
        return auth

    db = SessionLocal()

    try:

        companies = CompanyService.get_all(db)

        return templates.TemplateResponse(
            "companies/index.html",
            {
                "request": request,
                "companies": companies,
                "username": request.session["username"],
                "APP_NAME": "GuardTour Enterprise",
            },
        )

    finally:
        db.close()


@router.post("/create")
def create_company(
    company_code: str = Form(...),
    company_name: str = Form(...),
    address: str = Form(""),
    contact_person: str = Form(""),
    mobile: str = Form(""),
    email: str = Form(""),
):

    db = SessionLocal()

    try:

        CompanyService.create(
            db,
            {
                "company_code": company_code,
                "company_name": company_name,
                "address": address,
                "contact_person": contact_person,
                "mobile": mobile,
                "email": email,
                "logo": "",
                "is_active": True,
            },
        )

    finally:
        db.close()

    return RedirectResponse(
        "/companies",
        status_code=303,
    )