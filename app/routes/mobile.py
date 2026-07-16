from datetime import datetime

from fastapi import APIRouter, HTTPException, Form

from database.connection import SessionLocal

from services.gps_service import GPSService
from services.patrol_log_service import PatrolLogService
from services.patrol_run_service import PatrolRunService
from services.alert_service import AlertService

router = APIRouter(
    prefix="/mobile",
    tags=["Mobile"],
)


@router.post("/scan")
def scan_qr(
    patrol_run_id: int = Form(...),
    checkpoint_id: int = Form(...),
    latitude: float = Form(...),
    longitude: float = Form(...),
):

    db = SessionLocal()

    try:

        run = PatrolRunService.get(
            db,
            patrol_run_id,
        )

        if not run:
            print(">>> Patrol Run not found")
            raise HTTPException(
                status_code=404,
                detail="Patrol Run not found",
            )

        next_log = PatrolLogService.get_next_pending(
            db,
            patrol_run_id,
        )

        if not next_log:
            print(">>> Patrol already completed")
            raise HTTPException(
                status_code=400,
                detail="Patrol already completed",
            )

        if next_log.checkpoint_id != checkpoint_id:
            print(
                f">>> Wrong checkpoint order "
                f"(expected={next_log.checkpoint_id}, got={checkpoint_id})"
            )
            raise HTTPException(
                status_code=400,
                detail="Wrong checkpoint order",
            )

        inside, distance = GPSService.inside_radius(
            latitude,
            longitude,
            next_log.checkpoint.latitude,
            next_log.checkpoint.longitude,
            20,
        )

        if not inside:

            print(f">>> Too far ({distance:.2f} meters)")

            return {
                "success": False,
                "message": "Too far from checkpoint",
                "distance": distance,
            }

        next_log.scan_time = datetime.utcnow()
        db.commit()

        if PatrolLogService.all_completed(
            db,
            patrol_run_id,
        ):

            print(">>> Patrol completed")

            run.status = "Completed"
            run.completed_at = datetime.utcnow()
            db.commit()

            print(">>> Creating alert")

            AlertService.create(
                db,
                "Patrol",
                "Patrol Completed",
                f"{run.patrol.patrol_name} completed successfully by {run.guard.full_name}",
                "Info",
            )

            print(">>> Alert created")

        return {
            "success": True,
            "message": "Checkpoint scanned",
            "distance": distance,
        }

    finally:
        db.close()


@router.get("/my-patrol/{guard_id}")
def my_patrol(
    guard_id: int,
):

    db = SessionLocal()

    try:

        run = PatrolRunService.get_running_by_guard(
            db,
            guard_id,
        )

        if not run:

            return {
                "success": False,
                "message": "No running patrol",
            }

        next_log = PatrolLogService.get_next_pending(
            db,
            run.id,
        )

        if not next_log:

            return {
                "success": False,
                "message": "Patrol completed",
            }

        cp = next_log.checkpoint

        return {
            "success": True,
            "patrol_run_id": run.id,
            "sequence": next_log.sequence_no,
            "checkpoint_id": cp.id,
            "checkpoint_name": cp.checkpoint_name,
            "latitude": cp.latitude,
            "longitude": cp.longitude,
        }

    finally:
        db.close()