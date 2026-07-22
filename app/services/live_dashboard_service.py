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

        return {

            "devices": [
                {
                    "device_code": d.device_code,
                    "guard": d.guard.full_name if d.guard else None,
                    "guard_id": d.guard_id,
                    "battery": d.battery,
                    "latitude": d.latitude,
                    "longitude": d.longitude,
                    "online": d.is_online,
                    "last_seen": (
                        d.last_seen.isoformat()
                        if d.last_seen else None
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

            "patrols": [
                {
                    "id": run.id,
                    "guard_id": run.guard_id,
                    "guard": run.guard.full_name,
                    "patrol": run.patrol.patrol_name,
                    "logs": [
                        {
                            "checkpoint_id": log.checkpoint_id,
                            "checkpoint": log.checkpoint.checkpoint_name,
                            "latitude": log.checkpoint.latitude,
                            "longitude": log.checkpoint.longitude,
                            "completed": log.scan_time is not None,
                            "sequence": log.sequence_no,
                        }
                        for log in PatrolLogService.get_by_run_ordered(
                            db,
                            run.id,
                        )
                    ],
                }
                for run in runs
            ],
        }