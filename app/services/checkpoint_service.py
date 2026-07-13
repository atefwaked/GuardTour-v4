from sqlalchemy import or_
from sqlalchemy.orm import Session

from models.checkpoint import Checkpoint
from models.patrol_template_detail import PatrolTemplateDetail
from models.patrol_log import PatrolLog


class CheckpointService:

    @staticmethod
    def get_all(db: Session):
        return (
            db.query(Checkpoint)
            .order_by(Checkpoint.id.desc())
            .all()
        )

    @staticmethod
    def search(db: Session, keyword: str):
        return (
            db.query(Checkpoint)
            .filter(
                or_(
                    Checkpoint.checkpoint_code.ilike(f"%{keyword}%"),
                    Checkpoint.checkpoint_name.ilike(f"%{keyword}%"),
                    Checkpoint.location.ilike(f"%{keyword}%"),
                )
            )
            .order_by(Checkpoint.id.desc())
            .all()
        )

    @staticmethod
    def get(db: Session, checkpoint_id: int):
        return (
            db.query(Checkpoint)
            .filter(Checkpoint.id == checkpoint_id)
            .first()
        )

    @staticmethod
    def create(db: Session, data: dict):
        checkpoint = Checkpoint(**data)

        db.add(checkpoint)
        db.commit()
        db.refresh(checkpoint)

        return checkpoint

    @staticmethod
    def update(db: Session, checkpoint: Checkpoint, data: dict):

        for key, value in data.items():
            setattr(checkpoint, key, value)

        db.commit()
        db.refresh(checkpoint)

        return checkpoint

    @staticmethod
    def is_used(db: Session, checkpoint_id: int):

        if (
            db.query(PatrolTemplateDetail)
            .filter(
                PatrolTemplateDetail.checkpoint_id == checkpoint_id
            )
            .count()
            > 0
        ):
            return True

        if (
            db.query(PatrolLog)
            .filter(
                PatrolLog.checkpoint_id == checkpoint_id
            )
            .count()
            > 0
        ):
            return True

        return False

    @staticmethod
    def delete(db: Session, checkpoint: Checkpoint):

        if CheckpointService.is_used(
            db,
            checkpoint.id,
        ):
            raise ValueError(
                "Checkpoint is used by Patrol Templates or Patrol Runs."
            )

        db.delete(checkpoint)
        db.commit()