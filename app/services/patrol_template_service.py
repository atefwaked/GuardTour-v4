from sqlalchemy.orm import Session

from models.patrol_template import PatrolTemplate
from models.patrol_template_detail import PatrolTemplateDetail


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
    def update(
        db: Session,
        patrol_id: int,
        data: dict,
    ):

        patrol = PatrolTemplateService.get(
            db,
            patrol_id,
        )

        if not patrol:
            return None

        for key, value in data.items():
            setattr(
                patrol,
                key,
                value,
            )

        db.commit()
        db.refresh(patrol)

        return patrol

    @staticmethod
    def delete(
        db: Session,
        patrol_id: int,
    ):

        patrol = PatrolTemplateService.get(
            db,
            patrol_id,
        )

        if not patrol:
            return False

        db.query(PatrolTemplateDetail).filter(
            PatrolTemplateDetail.patrol_template_id == patrol_id
        ).delete(synchronize_session=False)

        db.delete(patrol)

        db.commit()

        return True