from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from core.auth import login_required, require_role
from database.connection import SessionLocal
from schemas.user import UserCreate, UserUpdate
from services.user_service import UserService

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/users")
def users_page(request: Request):

    auth = login_required(request)
    if auth:
        return auth

    require_role(request, ["admin"])

    db = SessionLocal()

    try:

        users = UserService.get_all(db)

        return templates.TemplateResponse(
            "users/index.html",
            {
                "request": request,
                "users": users,
                "username": request.session["username"],
            },
        )

    finally:
        db.close()


@router.get("/users/{user_id}/edit")
def edit_user_page(
    request: Request,
    user_id: int,
):

    auth = login_required(request)
    if auth:
        return auth

    require_role(request, ["admin"])

    db = SessionLocal()

    try:

        user = UserService.get_by_id(db, user_id)

        return templates.TemplateResponse(
            "users/edit.html",
            {
                "request": request,
                "user": user,
                "username": request.session["username"],
            },
        )

    finally:
        db.close()


@router.post("/users/create")
def create_user(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
    full_name: str = Form(...),
    email: str = Form(""),
    phone: str = Form(""),
    role: str = Form("viewer"),
    is_active: bool = Form(True),
):

    auth = login_required(request)
    if auth:
        return auth

    require_role(request, ["admin"])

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
    request: Request,
    user_id: int,
    full_name: str = Form(...),
    email: str = Form(""),
    phone: str = Form(""),
    role: str = Form(...),
    is_active: bool = Form(False),
):

    auth = login_required(request)
    if auth:
        return auth

    require_role(request, ["admin"])

    db = SessionLocal()

    try:

        data = UserUpdate(
            full_name=full_name,
            email=email if email else None,
            phone=phone if phone else None,
            role=role,
            is_active=is_active,
        )

        UserService.update(
            db=db,
            user_id=user_id,
            data=data,
        )

        return RedirectResponse(
            "/users",
            status_code=303,
        )

    finally:
        db.close()


@router.post("/users/{user_id}/delete")
def delete_user(
    request: Request,
    user_id: int,
):

    auth = login_required(request)
    if auth:
        return auth

    require_role(request, ["admin"])

    db = SessionLocal()

    try:

        UserService.delete(
            db=db,
            user_id=user_id,
        )

        return RedirectResponse(
            "/users",
            status_code=303,
        )

    finally:
        db.close()
