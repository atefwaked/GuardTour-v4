from fastapi import APIRouter, Request, HTTPException
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from database.connection import SessionLocal
from models.patrol_run import PatrolRun
from models.patrol_log import PatrolLog

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/patrols/{patrol_id}")
async def patrol_details(
    request: Request,
    patrol_id: int,
):

    db: Session = SessionLocal()

    try:

        patrol = (
            db.query(PatrolRun)
            .filter(PatrolRun.id == patrol_id)
            .first()
        )

        if not patrol:
            raise HTTPException(
                status_code=404,
                detail="Patrol not found",
            )

        logs = (
            db.query(PatrolLog)
            .filter(
                PatrolLog.patrol_run_id == patrol_id
            )
            .order_by(PatrolLog.sequence_no)
            .all()
        )

        return templates.TemplateResponse(
            "patrols/details.html",
            {
                "request": request,
                "patrol": patrol,
                "guard": patrol.guard,
                "logs": logs,
            },
        )

    finally:
        db.close()