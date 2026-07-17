from sqlalchemy.orm import Session

from models.audit_log import AuditLog


class AuditLogService:

    @staticmethod
    def get_all(db: Session):
        return (
            db.query(AuditLog)
            .order_by(AuditLog.id.desc())
            .all()
        )

    @staticmethod
    def search(
        db: Session,
        username: str = "",
        module: str = "",
        action: str = "",
    ):

        query = db.query(AuditLog)

        if username:
            query = query.filter(AuditLog.username.ilike(f"%{username}%"))

        if module:
            query = query.filter(AuditLog.module == module)

        if action:
            query = query.filter(AuditLog.action == action)

        return (
            query.order_by(AuditLog.id.desc())
            .all()
        )