from datetime import datetime

from fastapi import APIRouter, Form, HTTPException

from database.connection import SessionLocal
from services.alert_service import AlertService
from services.gps_service import GPSService
from services.live_event_service import LiveEventService
from services.patrol_log_service import PatrolLogService
from services.patrol_run_service import PatrolRunService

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

        run = PatrolRunService.get(db, patrol_run_id)

        if not run:
            raise HTTPException(
                status_code=404,
                detail="Patrol Run not found",
            )

        next_log = PatrolLogService.get_next_pending(
            db,
            patrol_run_id,
        )

        print("========== SCAN REQUEST ==========")
        print(f"Run ID: {patrol_run_id}")
        print(f"Checkpoint Received: {checkpoint_id}")

        if next_log:
            print(f"Expected Checkpoint: {next_log.checkpoint_id}")
            print(f"Scan Time: {next_log.scan_time}")

        if not next_log:
            print(">>> ERROR: Patrol already completed")
            raise HTTPException(
                status_code=400,
                detail="Patrol already completed",
            )

        if next_log.checkpoint_id != checkpoint_id:
            print(
                f">>> ERROR: Wrong checkpoint order "
                f"(expected={next_log.checkpoint_id}, received={checkpoint_id})"
            )
            raise HTTPException(
                status_code=400,
                detail="Wrong checkpoint order",
            )

        if next_log.scan_time is not None:
            print(">>> ERROR: Checkpoint already scanned")
            raise HTTPException(
                status_code=400,
                detail="Checkpoint already scanned",
            )

        inside, distance = GPSService.inside_radius(
            latitude,
            longitude,
            next_log.checkpoint.latitude,
            next_log.checkpoint.longitude,
            20,
        )

        if not inside:
            print(f">>> ERROR: Too far ({distance:.2f}m)")
            return {
                "success": False,
                "message": "Too far from checkpoint",
                "distance": round(distance, 2),
            }

        next_log.scan_time = datetime.utcnow()

        if hasattr(next_log, "scan_latitude"):
            next_log.scan_latitude = latitude

        if hasattr(next_log, "scan_longitude"):
            next_log.scan_longitude = longitude

        if hasattr(next_log, "scan_distance"):
            next_log.scan_distance = distance

        db.commit()
        db.refresh(next_log)

        print(">>> CHECKPOINT SAVED")

        # إرسال الحدث لجميع شاشات الـ Dashboard
        LiveEventService.checkpoint_scanned(next_log)

        if PatrolLogService.all_completed(db, patrol_run_id):

            run.status = "Completed"
            run.completed_at = datetime.utcnow()

            db.commit()
            db.refresh(run)

            AlertService.create(
                db,
                "Patrol",
                "Patrol Completed",
                f"{run.patrol.patrol_name} completed successfully by {run.guard.full_name}",
                "Info",
            )

            if hasattr(LiveEventService, "patrol_completed"):
                LiveEventService.patrol_completed(run)

        return {
            "success": True,
            "message": "Checkpoint scanned successfully",
            "distance": round(distance, 2),
        }

    finally:
        db.close()


@router.get("/my-patrol/{guard_id}")
def my_patrol(guard_id: int):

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

        checkpoint = next_log.checkpoint

        return {
            "success": True,
            "patrol_run_id": run.id,
            "guard": run.guard.full_name,
            "patrol": run.patrol.patrol_name,
            "sequence": next_log.sequence_no,
            "checkpoint_id": checkpoint.id,
            "checkpoint_name": checkpoint.checkpoint_name,
            "latitude": checkpoint.latitude,
            "longitude": checkpoint.longitude,
        }

    finally:
        db.close()
