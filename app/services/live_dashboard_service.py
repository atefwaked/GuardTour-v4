from sqlalchemy.orm import Session

from models.device import Device
from models.checkpoint import Checkpoint

from services.patrol_run_service import PatrolRunService
from services.patrol_log_service import PatrolLogService


class LiveDashboardService:

    @staticmethod
    def get_dashboard(db: Session):

        devices = db.query(Device).all()
        checkpoints = db.query(Checkpoint).all()
        runs = PatrolRunService.get_running(db)

        patrols = []

        for run in runs:

            logs = PatrolLogService.get_by_run_ordered(
                db,
                run.id,
            )

            completed = sum(
                1 for log in logs
                if log.scan_time is not None
            )

            total = len(logs)

            progress = (
                round((completed / total) * 100, 1)
                if total
                else 0
            )

            current_log = next(
                (
                    log
                    for log in logs
                    if log.scan_time is None
                ),
                None,
            )

            patrols.append(
                {
                    "id": run.id,
                    "guard_id": run.guard_id,
                    "guard": (
                        run.guard.full_name
                        if run.guard
                        else "Unknown Guard"
                    ),
                    "patrol": (
                        run.patrol.patrol_name
                        if run.patrol
                        else "Unknown Patrol"
                    ),
                    "progress": progress,
                    "completed": completed,
                    "total": total,
                    "next_checkpoint": (
                        current_log.checkpoint.checkpoint_name
                        if current_log
                        and current_log.checkpoint
                        else None
                    ),
                    "logs": [
                        {
                            "checkpoint_id": log.checkpoint_id,
                            "checkpoint": (
                                log.checkpoint.checkpoint_name
                                if log.checkpoint
                                else "Unknown Checkpoint"
                            ),
                            "latitude": (
                                log.checkpoint.latitude
                                if log.checkpoint
                                else None
                            ),
                            "longitude": (
                                log.checkpoint.longitude
                                if log.checkpoint
                                else None
                            ),
                            "completed": log.scan_time is not None,
                            "sequence": log.sequence_no,
                        }
                        for log in logs
                    ],
                }
            )

        return {
            "devices": [
                {
                    "device_code": d.device_code,
                    "guard": (
                        d.guard.full_name
                        if d.guard
                        else None
                    ),
                    "guard_id": d.guard_id,
                    "battery": d.battery,
                    "latitude": d.latitude,
                    "longitude": d.longitude,
                    "online": d.is_online,
                    "last_seen": (
                        d.last_seen.isoformat()
                        if d.last_seen
                        else None
                    ),
                }
                for d in devices
            ],
            "checkpoints": [
                {
                    "id": cp.id,
                    "name": cp.checkpoint_name,
                    "latitude": cp.latitude,
                    "longitude": cp.longitude,
                    "location": cp.location,
                }
                for cp in checkpoints
            ],
            "patrols": patrols,
        }