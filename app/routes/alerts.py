from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

from database.connection import SessionLocal
from models.alert import Alert

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/alerts")
def alerts(request: Request):

    db = SessionLocal()

    try:

        alerts = (
            db.query(Alert)
            .order_by(Alert.created_at.desc())
            .all()
        )

        return templates.TemplateResponse(
            "alerts/index.html",
            {
                "request": request,
                "alerts": alerts,
            },
        )

    finally:
        db.close()