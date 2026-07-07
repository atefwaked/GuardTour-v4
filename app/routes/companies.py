from fastapi import APIRouter, Request, Form, HTTPException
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

        keyword = request.query_params.get("search", "").strip()

        if keyword:
            companies = CompanyService.search(db, keyword)
        else:
            companies = CompanyService.get_all(db)

        return templates.TemplateResponse(
            "companies/index.html",
            {
                "request": request,
                "companies": companies,
                "search": keyword,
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


@router.get("/{company_id}")
def company_details(
    company_id: int,
    request: Request,
):

    auth = login_required(request)

    if auth:
        return auth

    db = SessionLocal()

    try:

        company = CompanyService.get(db, company_id)

        if not company:
            raise HTTPException(status_code=404)

        return templates.TemplateResponse(
            "companies/details.html",
            {
                "request": request,
                "company": company,
                "username": request.session["username"],
            },
        )

    finally:
        db.close()
