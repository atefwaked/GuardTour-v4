from sqlalchemy.orm import Session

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
    def create(db: Session, data: dict):

        item = PatrolRun(**data)

        db.add(item)

        db.commit()

        db.refresh(item)

        return item