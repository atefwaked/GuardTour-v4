from datetime import datetime

from sqlalchemy.orm import Session

from models.patrol_log import PatrolLog
from services.live_event_service import LiveEventService


class PatrolLogService:

    @staticmethod
    def create(db: Session, data: dict):

        item = PatrolLog(**data)

        db.add(item)
        db.commit()
        db.refresh(item)

        return item

    @staticmethod
    def get(db: Session, log_id: int):

        return (
            db.query(PatrolLog)
            .filter(PatrolLog.id == log_id)
            .first()
        )

    @staticmethod
    def get_all(db: Session):

        return (
            db.query(PatrolLog)
            .order_by(
                PatrolLog.sequence_no.asc()
            )
            .all()
        )

    @staticmethod
    def get_by_run(
        db: Session,
        run_id: int,
    ):

        return (
            db.query(PatrolLog)
            .filter(
                PatrolLog.patrol_run_id == run_id
            )
            .order_by(
                PatrolLog.sequence_no.asc()
            )
            .all()
        )

    @staticmethod
    def get_by_run_ordered(
        db: Session,
        run_id: int,
    ):

        return (
            db.query(PatrolLog)
            .filter(
                PatrolLog.patrol_run_id == run_id
            )
            .order_by(
                PatrolLog.sequence_no.asc()
            )
            .all()
        )

    @staticmethod
    def get_next_pending(
        db: Session,
        run_id: int,
    ):

        return (
            db.query(PatrolLog)
            .filter(
                PatrolLog.patrol_run_id == run_id,
                PatrolLog.scan_time.is_(None),
            )
            .order_by(
                PatrolLog.sequence_no.asc()
            )
            .first()
        )

    @staticmethod
    def all_completed(
        db: Session,
        run_id: int,
    ):

        return (
            db.query(PatrolLog)
            .filter(
                PatrolLog.patrol_run_id == run_id,
                PatrolLog.scan_time.is_(None),
            )
            .count()
            == 0
        )

    @staticmethod
    def scan(
        db: Session,
        log: PatrolLog,
    ):

        log.scan_time = datetime.utcnow()

        db.commit()
        db.refresh(log)

        # إرسال حدث لحظي إلى الـ Dashboard
        LiveEventService.checkpoint_scanned(log)

        return log