from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

from database.connection import SessionLocal
from models.user import User

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/users")
def users_page(request: Request):

    db = SessionLocal()

    users = db.query(User).all()

    db.close()

    return templates.TemplateResponse(
        "users/index.html",
        {
            "request": request,
            "users": users,
        },
    )