from datetime import datetime, timedelta

from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

from database.connection import SessionLocal
from models.patrol_run import PatrolRun

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/alerts")
def alerts(request: Request):

    db = SessionLocal()

    try:

        alerts = []

        running_patrols = (
            db.query(PatrolRun)
            .filter(PatrolRun.status == "Running")
            .all()
        )

        now = datetime.utcnow()

        for run in running_patrols:

            if run.started_at:

                elapsed = now - run.started_at

                if elapsed > timedelta(minutes=30):

                    alerts.append({

                        "level": "Warning",

                        "title": "Late Patrol",

                        "message":
                            f"{run.patrol.patrol_name} - {run.guard.full_name} "
                            f"running for {int(elapsed.total_seconds()/60)} minutes"

                    })

        if len(alerts) == 0:

            alerts.append({

                "level": "Info",

                "title": "System Normal",

                "message": "No active alerts."

            })

        return templates.TemplateResponse(

            "alerts/index.html",

            {

                "request": request,

                "alerts": alerts,

            },

        )

    finally:

        db.close()