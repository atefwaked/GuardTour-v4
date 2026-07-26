from sqlalchemy.orm import Session

from models.backup import Backup


class BackupHistoryService:

    @staticmethod
    def get_backups(db: Session):

        return (
            db.query(Backup)
            .order_by(Backup.created_at.desc())
            .all()
        )