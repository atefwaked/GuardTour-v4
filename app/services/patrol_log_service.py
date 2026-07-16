from sqlalchemy.orm import Session

from models.patrol_log import PatrolLog


class PatrolLogService:

    @staticmethod
    def create(db: Session, data: dict):

        item = PatrolLog(**data)

        db.add(item)
        db.commit()
        db.refresh(item)

        return item

    @staticmethod
    def get_by_run(db: Session, run_id: int):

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
    def get_pending(
        db: Session,
        patrol_run_id: int,
        checkpoint_id: int,
    ):

        return (
            db.query(PatrolLog)
            .filter(
                PatrolLog.patrol_run_id == patrol_run_id,
                PatrolLog.checkpoint_id == checkpoint_id,
                PatrolLog.scan_time.is_(None),
            )
            .first()
        )

    @staticmethod
    def get_next_pending(
        db: Session,
        patrol_run_id: int,
    ):

        return (
            db.query(PatrolLog)
            .filter(
                PatrolLog.patrol_run_id == patrol_run_id,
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
        patrol_run_id: int,
    ):

        remaining = (
            db.query(PatrolLog)
            .filter(
                PatrolLog.patrol_run_id == patrol_run_id,
                PatrolLog.scan_time.is_(None),
            )
            .count()
        )

        print(f">>> Remaining checkpoints: {remaining}")

        return remaining == 0

        remaining = (
            db.query(PatrolLog)
            .filter(
                PatrolLog.patrol_run_id == patrol_run_id,
                PatrolLog.scan_time.is_(None),
            )
            .count()
        )

        return remaining == 0