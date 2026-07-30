from math import radians, sin, cos, sqrt, atan2

from fastapi import APIRouter, HTTPException, Request
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from database.connection import SessionLocal
from models.patrol_log import PatrolLog
from models.patrol_run import PatrolRun

router = APIRouter()

templates = Jinja2Templates(directory="templates")


def calculate_distance(logs):
    if len(logs) < 2:
        return 0.0

    total = 0.0
    R = 6371.0

    for i in range(len(logs) - 1):
        cp1 = logs[i].checkpoint
        cp2 = logs[i + 1].checkpoint

        if not cp1 or not cp2:
            continue

        if cp1.latitude is None or cp1.longitude is None:
            continue

        if cp2.latitude is None or cp2.longitude is None:
            continue

        lat1 = radians(float(cp1.latitude))
        lon1 = radians(float(cp1.longitude))
        lat2 = radians(float(cp2.latitude))
        lon2 = radians(float(cp2.longitude))

        dlat = lat2 - lat1
        dlon = lon2 - lon1

        a = sin(dlat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2

        c = 2 * atan2(sqrt(a), sqrt(1 - a))
        total += R * c

    return round(total, 2)


@router.get("/patrols/{patrol_id}")
async def patrol_details(request: Request, patrol_id: int):

    db: Session = SessionLocal()

    try:
        patrol = db.query(PatrolRun).filter(PatrolRun.id == patrol_id).first()

        if not patrol:
            raise HTTPException(
                status_code=404,
                detail="Patrol not found",
            )

        logs = (
            db.query(PatrolLog)
            .filter(PatrolLog.patrol_run_id == patrol_id)
            .order_by(PatrolLog.sequence_no)
            .all()
        )

        duration = "-"

        if patrol.started_at and patrol.completed_at:
            diff = patrol.completed_at - patrol.started_at
            seconds = int(diff.total_seconds())
            hours = seconds // 3600
            minutes = (seconds % 3600) // 60
            duration = f"{hours}h {minutes}m"

        visited = len(logs)

        # مؤقتًا لأن العلاقة details غير موجودة في الموديل حتى الآن
        total = visited

        completion = round((visited / total) * 100) if total else 0

        distance = calculate_distance(logs)

        return templates.TemplateResponse(
            "patrols/details.html",
            {
                "request": request,
                "patrol": patrol,
                "guard": patrol.guard,
                "logs": logs,
                "duration": duration,
                "completion": completion,
                "distance": distance,
                "status": patrol.status,
                "started_at": patrol.started_at,
                "completed_at": patrol.completed_at,
                "visited_checkpoints": visited,
                "total_checkpoints": total,
            },
        )

    finally:
        db.close()
