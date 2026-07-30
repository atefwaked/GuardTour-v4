from datetime import datetime

from fastapi import APIRouter, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from database.connection import SessionLocal
from services.auth_service import AuthService

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/login")
def login_page(request: Request):

    if request.session.get("user_id"):
        return RedirectResponse("/", status_code=302)

    return templates.TemplateResponse(
        "auth/login.html",
        {
            "request": request,
            "title": "Login",
        },
    )


@router.post("/login")
def login(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
):

    db = SessionLocal()

    try:

        user = AuthService.authenticate(
            db,
            username,
            password,
        )

        if not user:

            return templates.TemplateResponse(
                "auth/login.html",
                {
                    "request": request,
                    "title": "Login",
                    "error": "Invalid username or password",
                },
            )

        # Update last login
        user.last_login = datetime.utcnow()
        db.commit()

        # Create session
        request.session["user_id"] = user.id
        request.session["username"] = user.username
        request.session["role"] = user.role

        return RedirectResponse(
            "/",
            status_code=302,
        )

    finally:

        db.close()


@router.get("/logout")
def logout(request: Request):

    request.session.clear()

    return RedirectResponse(
        "/login",
        status_code=302,
    )
