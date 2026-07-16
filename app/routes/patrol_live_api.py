from datetime import datetime

from fastapi import APIRouter, HTTPException

from database.connection import SessionLocal
from services.patrol_run_service import PatrolRunService
from services.patrol_log_service import PatrolLogService

router = APIRouter(
    prefix="/api/live",
    tags=["Live Patrol API"],
)


@router.get("/patrol/{run_id}")
def patrol_live(run_id: int):

    db = SessionLocal()

    try:

        run = PatrolRunService.get(db, run_id)

        if not run:
            raise HTTPException(status_code=404)

        logs = PatrolLogService.get_by_run(db, run_id)

        completed = sum(
            1 for log in logs
            if log.scan_time is not None
        )

        total = len(logs)

        progress = int((completed / total) * 100) if total else 0

        if run.started_at:
            elapsed = datetime.utcnow() - run.started_at
        else:
            elapsed = datetime.utcnow() - run.created_at

        hours, remainder = divmod(
            int(elapsed.total_seconds()),
            3600,
        )

        minutes, seconds = divmod(
            remainder,
            60,
        )

        elapsed_text = f"{hours:02}:{minutes:02}:{seconds:02}"

        next_checkpoint = None

        for log in logs:
            if log.scan_time is None:
                next_checkpoint = log.checkpoint.checkpoint_name
                break

        return {
            "status": run.status,
            "progress": progress,
            "completed": completed,
            "total": total,
            "elapsed": elapsed_text,
            "next_checkpoint": next_checkpoint,
            "logs": [
                {
                    "sequence": log.sequence_no,
                    "checkpoint": log.checkpoint.checkpoint_name,
                    "completed": log.scan_time is not None,
                    "scan_time": (
                        log.scan_time.strftime("%Y-%m-%d %H:%M")
                        if log.scan_time
                        else None
                    ),
                }
                for log in logs
            ],
        }

    finally:
        db.close()