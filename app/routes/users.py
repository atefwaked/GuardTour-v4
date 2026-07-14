from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from database.connection import SessionLocal
from schemas.user import UserCreate
from services.user_service import UserService

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/users")
def users_page(request: Request):

    db = SessionLocal()

    try:
        users = UserService.get_all(db)

        return templates.TemplateResponse(
            "users/index.html",
            {
                "request": request,
                "users": users,
            },
        )

    finally:
        db.close()


@router.post("/users/create")
def create_user(
    username: str = Form(...),
    password: str = Form(...),
    full_name: str = Form(...),
    email: str = Form(""),
    phone: str = Form(""),
    role: str = Form("viewer"),
    is_active: bool = Form(True),
):

    db = SessionLocal()

    try:

        data = UserCreate(
            username=username,
            password=password,
            full_name=full_name,
            email=email if email else None,
            phone=phone if phone else None,
            role=role,
            is_active=is_active,
        )

        UserService.create(db, data)

        return RedirectResponse(
            "/users",
            status_code=303,
        )

    finally:
        db.close()


@router.post("/users/{user_id}/edit")
def edit_user(
    user_id: int,
    full_name: str = Form(...),
    email: str = Form(""),
    phone: str = Form(""),
    role: str = Form(...),
    is_active: bool = Form(False),
):

    db = SessionLocal()

    try:

        UserService.update(
            db=db,
            user_id=user_id,
            full_name=full_name,
            email=email if email else None,
            phone=phone if phone else None,
            role=role,
            is_active=is_active,
        )

        return RedirectResponse(
            "/users",
            status_code=303,
        )

    finally:
        db.close()