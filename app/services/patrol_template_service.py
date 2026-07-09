from sqlalchemy.orm import Session

from models.patrol_template import PatrolTemplate


class PatrolTemplateService:

    @staticmethod
    def get_all(db: Session):
        return (
            db.query(PatrolTemplate)
            .order_by(PatrolTemplate.id.desc())
            .all()
        )

    @staticmethod
    def get(db: Session, patrol_id: int):
        return (
            db.query(PatrolTemplate)
            .filter(PatrolTemplate.id == patrol_id)
            .first()
        )

    @staticmethod
    def create(db: Session, data: dict):
        patrol = PatrolTemplate(**data)
        db.add(patrol)
        db.commit()
        db.refresh(patrol)
        return patrol

    @staticmethod
    def update(db: Session, patrol: PatrolTemplate, data: dict):

        for key, value in data.items():
            setattr(patrol, key, value)

        db.commit()
        db.refresh(patrol)

        return patrol

    @staticmethod
    def delete(db: Session, patrol: PatrolTemplate):

        db.delete(patrol)
        db.commit()