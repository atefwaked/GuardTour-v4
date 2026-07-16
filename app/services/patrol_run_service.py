from sqlalchemy.orm import Session
from datetime import datetime

from models.patrol_run import PatrolRun


class PatrolRunService:

    @staticmethod
    def get_all(db: Session):
        return (
            db.query(PatrolRun)
            .order_by(PatrolRun.id.desc())
            .all()
        )

    @staticmethod
    def get(db: Session, run_id: int):
        return (
            db.query(PatrolRun)
            .filter(PatrolRun.id == run_id)
            .first()
        )

    @staticmethod
    def get_running_by_guard(
        db: Session,
        guard_id: int,
    ):
        return (
            db.query(PatrolRun)
            .filter(
                PatrolRun.guard_id == guard_id,
                PatrolRun.status == "Running",
            )
            .order_by(PatrolRun.id.desc())
            .first()
        )

    @staticmethod
    def create(db: Session, data: dict):

        running = PatrolRunService.get_running_by_guard(
            db,
            data["guard_id"],
        )

        if running:
            raise ValueError(
                f"Guard #{data['guard_id']} already has a running patrol."
            )

        item = PatrolRun(**data)

        db.add(item)
        db.commit()
        db.refresh(item)

        return item
    @staticmethod
    def complete(
        db: Session,
        run: PatrolRun,
    ):

        run.status = "Completed"
        run.completed_at = datetime.utcnow()

        db.commit()
        db.refresh(run)

        return run

    @staticmethod
    def get_running(db: Session):

        return (
            db.query(PatrolRun)
            .filter(PatrolRun.status == "Running")
            .order_by(PatrolRun.id.desc())
            .all()
        )