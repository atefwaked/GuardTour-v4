from sqlalchemy.orm import Session

from models.patrol_template_detail import PatrolTemplateDetail


class PatrolTemplateDetailService:

    @staticmethod
    def get_by_patrol(db: Session, patrol_id: int):
        return (
            db.query(PatrolTemplateDetail)
            .filter(
                PatrolTemplateDetail.patrol_template_id == patrol_id
            )
            .order_by(
                PatrolTemplateDetail.sequence_no.asc()
            )
            .all()
        )

    @staticmethod
    def get(db: Session, detail_id: int):
        return (
            db.query(PatrolTemplateDetail)
            .filter(PatrolTemplateDetail.id == detail_id)
            .first()
        )

    @staticmethod
    def create(db: Session, data: dict):

        item = PatrolTemplateDetail(**data)

        db.add(item)

        db.commit()

        db.refresh(item)

        return item

    @staticmethod
    def delete(db: Session, item):

        db.delete(item)

        db.commit()
          
    def next_sequence(db: Session, patrol_id: int):

        last = (
            db.query(PatrolTemplateDetail)
            .filter(
                PatrolTemplateDetail.patrol_template_id == patrol_id
            )
            .order_by(
                PatrolTemplateDetail.sequence_no.desc()
            )
            .first()
        )

        if last:
            return last.sequence_no + 1

        return 1