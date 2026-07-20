from datetime import datetime

from sqlalchemy.orm import Session

from models.patrol_run import PatrolRun
from models.patrol_log import PatrolLog
from services.patrol_template_detail_service import PatrolTemplateDetailService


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
    def get_running(db: Session):
        return (
            db.query(PatrolRun)
            .filter(PatrolRun.status == "Running")
            .order_by(PatrolRun.id.desc())
            .all()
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

        details = PatrolTemplateDetailService.get_by_patrol(
            db,
            data["patrol_template_id"],
        )

        if not details:
            raise ValueError(
                "Patrol template has no checkpoints."
            )

        run = PatrolRun(**data)

        db.add(run)
        db.flush()

        for detail in details:
            db.add(
                PatrolLog(
                    patrol_run_id=run.id,
                    checkpoint_id=detail.checkpoint_id,
                    sequence_no=detail.sequence_no,
                    
                )
            )

        db.commit()
        db.refresh(run)

        return run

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
    def count_running(db: Session):
        return (
            db.query(PatrolRun)
            .filter(PatrolRun.status == "Running")
            .count()
        )

    @staticmethod
    def count_completed_today(
        db: Session,
        today_start,
    ):
        return (
            db.query(PatrolRun)
            .filter(
                PatrolRun.status == "Completed",
                PatrolRun.completed_at.is_not(None),
                PatrolRun.completed_at >= today_start,
            )
            .count()
        )