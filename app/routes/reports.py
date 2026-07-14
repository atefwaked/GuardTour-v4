from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

from database.connection import SessionLocal
from models.patrol_run import PatrolRun

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/reports")
def reports(request: Request):

    db = SessionLocal()

    try:

        patrols = (
            db.query(PatrolRun)
            .order_by(PatrolRun.id.desc())
            .all()
        )

        return templates.TemplateResponse(
            "reports/index.html",
            {
                "request": request,
                "title": "Reports",
                "patrols": patrols
            }
        )

    finally:

        db.close()