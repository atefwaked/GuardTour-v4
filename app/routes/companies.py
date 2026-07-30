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
    request: Request,
    company_code: str = Form(...),
    company_name: str = Form(...),
    address: str = Form(""),
    contact_person: str = Form(""),
    mobile: str = Form(""),
    email: str = Form(""),
):

    auth = login_required(request)
    if auth:
        return auth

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

        return RedirectResponse(
            "/companies",
            status_code=303,
        )

    finally:
        db.close()


@router.get("/{company_id}")
def company_details(
    request: Request,
    company_id: int,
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


@router.get("/{company_id}/edit")
def edit_company_page(
    request: Request,
    company_id: int,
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
            "companies/edit.html",
            {
                "request": request,
                "company": company,
                "username": request.session["username"],
            },
        )

    finally:
        db.close()


@router.post("/{company_id}/edit")
def edit_company(
    request: Request,
    company_id: int,
    company_code: str = Form(...),
    company_name: str = Form(...),
    address: str = Form(""),
    contact_person: str = Form(""),
    mobile: str = Form(""),
    email: str = Form(""),
    is_active: bool = Form(False),
):

    auth = login_required(request)
    if auth:
        return auth

    db = SessionLocal()

    try:

        company = CompanyService.get(db, company_id)

        if not company:
            raise HTTPException(status_code=404)

        CompanyService.update(
            db,
            company,
            {
                "company_code": company_code,
                "company_name": company_name,
                "address": address,
                "contact_person": contact_person,
                "mobile": mobile,
                "email": email,
                "is_active": is_active,
            },
        )

        return RedirectResponse(
            "/companies",
            status_code=303,
        )

    finally:
        db.close()


@router.post("/{company_id}/delete")
def delete_company(
    request: Request,
    company_id: int,
):

    auth = login_required(request)
    if auth:
        return auth

    db = SessionLocal()

    try:

        company = CompanyService.get(db, company_id)

        if not company:
            raise HTTPException(status_code=404)

        CompanyService.delete(
            db,
            company,
        )

        return RedirectResponse(
            "/companies",
            status_code=303,
        )

    finally:
        db.close()
