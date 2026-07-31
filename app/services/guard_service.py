from sqlalchemy import or_
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from models.guard import Guard
from models.patrol_run import PatrolRun


class GuardService:

    @staticmethod
    def get_all(db: Session):
        return db.query(Guard).order_by(Guard.id.desc()).all()

    @staticmethod
    def search(db: Session, keyword: str):
        return (
            db.query(Guard)
            .filter(
                or_(
                    Guard.guard_code.ilike(f"%{keyword}%"),
                    Guard.full_name.ilike(f"%{keyword}%"),
                    Guard.company.ilike(f"%{keyword}%"),
                )
            )
            .order_by(Guard.id.desc())
            .all()
        )

    @staticmethod
    def get(db: Session, guard_id: int):
        return db.query(Guard).filter(Guard.id == guard_id).first()

    @staticmethod
    def create(db: Session, data: dict):
        guard = Guard(**data)
        db.add(guard)
        db.commit()
        db.refresh(guard)
        return guard

    @staticmethod
    def update(db: Session, guard: Guard, data: dict):
        for key, value in data.items():
            setattr(guard, key, value)

        db.commit()
        db.refresh(guard)
        return guard

    @staticmethod
    def delete(db: Session, guard: Guard):

        running_patrol = (
            db.query(PatrolRun)
            .filter(
                PatrolRun.guard_id == guard.id,
                PatrolRun.status == "Running",
            )
            .first()
        )

        if running_patrol:
            return False, "This guard has an active patrol."

        try:
            db.delete(guard)
            db.commit()
            return True, "Guard deleted successfully."

        except IntegrityError:
            db.rollback()
            return False, "This guard is linked to other records."