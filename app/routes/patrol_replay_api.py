from fastapi import APIRouter
from sqlalchemy.orm import Session

from database.connection import SessionLocal
from models.patrol_run import PatrolRun
from models.patrol_log import PatrolLog

router = APIRouter(
    prefix="/api/patrol-replay",
    tags=["Patrol Replay"],
)


@router.get("/list")
def patrol_list():

    db: Session = SessionLocal()

    try:

        patrols = (
            db.query(PatrolRun)
            .order_by(PatrolRun.id.desc())
            .all()
        )

        result = []

        for p in patrols:

            result.append({

                "id": p.id,

                "guard": p.guard.full_name if p.guard else "",

                "patrol": p.patrol.patrol_name if p.patrol else "",

                "status": p.status,

                "started": p.started_at,

                "completed": p.completed_at,

                "checkpoints": (
                    db.query(PatrolLog)
                    .filter(PatrolLog.patrol_run_id == p.id)
                    .count()
                ),

            })

        return result

    finally:

        db.close()


@router.get("/{patrol_run_id}")
def patrol_details(patrol_run_id: int):

    db: Session = SessionLocal()

    try:

        logs = (
            db.query(PatrolLog)
            .filter(
                PatrolLog.patrol_run_id == patrol_run_id
            )
            .order_by(PatrolLog.sequence_no)
            .all()
        )

        result = []

        for log in logs:

            cp = log.checkpoint

            result.append({

                "checkpoint": cp.checkpoint_name,
                "latitude": cp.latitude,
                "longitude": cp.longitude,
                "time": log.scan_time,
                "sequence": log.sequence_no,

            })

        return result

    finally:

        db.close()