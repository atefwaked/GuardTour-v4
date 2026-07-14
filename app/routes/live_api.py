from fastapi import APIRouter
from database.connection import SessionLocal

from models.device import Device
from models.checkpoint import Checkpoint
from models.patrol_run import PatrolRun
from models.patrol_log import PatrolLog

router = APIRouter(
    prefix="/api/live",
    tags=["Live API"],
)


@router.get("/dashboard")
def dashboard_live():

    db = SessionLocal()

    try:

        devices = db.query(Device).all()

        checkpoints = db.query(Checkpoint).all()

        runs = (
            db.query(PatrolRun)
            .filter(PatrolRun.status == "Running")
            .all()
        )

        return {

            "devices": [

                {

                    "device_code": d.device_code,
                    "guard": d.guard.full_name if d.guard else None,
                    "battery": d.battery,
                    "latitude": d.latitude,
                    "longitude": d.longitude,
                    "online": d.is_online,
                    "last_seen": (
                        d.last_seen.isoformat()
                        if d.last_seen
                        else None
                    ),
                     "guard_id": d.guard_id,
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

                        for log in

                        db.query(PatrolLog)
                        .filter(
                            PatrolLog.patrol_run_id == run.id
                        )
                        .order_by(
                            PatrolLog.sequence_no.asc()
                        )
                        .all()

                    ]

                }

                for run in runs

            ]

        }

    finally:

        db.close()


@router.get("/devices")
def live_devices():

    db = SessionLocal()

    try:

        devices = db.query(Device).all()

        return [

            {

                "device_code": d.device_code,
                "guard": d.guard.full_name if d.guard else None,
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

        ]

    finally:

        db.close()