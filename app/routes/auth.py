from fastapi import APIRouter, Form, Request, status
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from database.connection import SessionLocal
from models.user import User
from core.security import verify_password

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/login")
def login_page(request: Request):
    return templates.TemplateResponse(
        "auth/login.html",
        {
            "request": request,
            "error": None,
        },
    )


@router.post("/login")
def login(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
):

    db: Session = SessionLocal()

    try:

        user = db.query(User).filter(User.username == username).first()

        if not user:
            return templates.TemplateResponse(
                "auth/login.html",
                {
                    "request": request,
                    "error": "Invalid username or password",
                },
                status_code=401,
            )

        if not verify_password(password, user.password_hash):
            return templates.TemplateResponse(
                "auth/login.html",
                {
                    "request": request,
                    "error": "Invalid username or password",
                },
                status_code=401,
            )

        request.session["user_id"] = user.id
        request.session["username"] = user.username
        request.session["role"] = user.role

        return RedirectResponse("/", status_code=status.HTTP_302_FOUND)

    finally:
        db.close()


@router.get("/logout")
def logout(request: Request):
    request.session.clear()
    return RedirectResponse("/login", status_code=status.HTTP_302_FOUND)