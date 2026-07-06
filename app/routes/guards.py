from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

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
