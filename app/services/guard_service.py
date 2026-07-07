from sqlalchemy.orm import Session

from models.guard import Guard


class GuardService:

    @staticmethod
    def get_all(db: Session):
        return (
            db.query(Guard)
            .order_by(Guard.id.desc())
            .all()
        )

    @staticmethod
    def get(db: Session, guard_id: int):
        return (
            db.query(Guard)
            .filter(Guard.id == guard_id)
            .first()
        )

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

        db.delete(guard)

        db.commit()
    @staticmethod
    def search(db: Session, keyword: str):

        return (
            db.query(Guard)
            .filter(
                (Guard.guard_code.ilike(f"%{keyword}%")) |
                (Guard.full_name.ilike(f"%{keyword}%")) |
                (Guard.company.ilike(f"%{keyword}%"))
            )
            .order_by(Guard.id.desc())
            .all()
        )    @staticmethod
    def search(db: Session, keyword: str):

        return (
            db.query(Guard)
            .filter(
                (Guard.guard_code.ilike(f"%{keyword}%")) |
                (Guard.full_name.ilike(f"%{keyword}%")) |
                (Guard.company.ilike(f"%{keyword}%"))
            )
            .order_by(Guard.id.desc())
            .all()
        )
    