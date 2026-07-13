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
            .filter(
                PatrolTemplateDetail.id == detail_id
            )
            .first()
        )

    @staticmethod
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

    @staticmethod
    def create(db: Session, data: dict):

        exists = (
            db.query(PatrolTemplateDetail)
            .filter(
                PatrolTemplateDetail.patrol_template_id == data["patrol_template_id"],
                PatrolTemplateDetail.checkpoint_id == data["checkpoint_id"],
            )
            .first()
        )

        if exists:
            return exists

        data["sequence_no"] = PatrolTemplateDetailService.next_sequence(
            db,
            data["patrol_template_id"],
        )

        item = PatrolTemplateDetail(**data)

        db.add(item)
        db.commit()
        db.refresh(item)

        return item

    @staticmethod
    def renumber(db: Session, patrol_id: int):

        items = (
            db.query(PatrolTemplateDetail)
            .filter(
                PatrolTemplateDetail.patrol_template_id == patrol_id
            )
            .order_by(
                PatrolTemplateDetail.sequence_no.asc()
            )
            .all()
        )

        for index, item in enumerate(items, start=1):
            item.sequence_no = index

        db.commit()

    @staticmethod
    def move_up(db: Session, detail_id: int):

        item = PatrolTemplateDetailService.get(db, detail_id)

        if not item or item.sequence_no == 1:
            return

        previous = (
            db.query(PatrolTemplateDetail)
            .filter(
                PatrolTemplateDetail.patrol_template_id == item.patrol_template_id,
                PatrolTemplateDetail.sequence_no == item.sequence_no - 1,
            )
            .first()
        )

        if not previous:
            return

        previous.sequence_no, item.sequence_no = (
            item.sequence_no,
            previous.sequence_no,
        )

        db.commit()

    @staticmethod
    def move_down(db: Session, detail_id: int):

        item = PatrolTemplateDetailService.get(db, detail_id)

        if not item:
            return

        next_item = (
            db.query(PatrolTemplateDetail)
            .filter(
                PatrolTemplateDetail.patrol_template_id == item.patrol_template_id,
                PatrolTemplateDetail.sequence_no == item.sequence_no + 1,
            )
            .first()
        )

        if not next_item:
            return

        next_item.sequence_no, item.sequence_no = (
            item.sequence_no,
            next_item.sequence_no,
        )

        db.commit()

    @staticmethod
    def delete(db: Session, item):

        patrol_id = item.patrol_template_id

        db.delete(item)

        db.commit()

        PatrolTemplateDetailService.renumber(
            db,
            patrol_id,
        )