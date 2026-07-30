from sqlalchemy.orm import Session

from models.audit_log import AuditLog


class AuditService:

    @staticmethod
    def log(
        db: Session,
        action: str,
        module: str,
        description: str,
        user_id: int | None = None,
        username: str | None = None,
        record_id: int | None = None,
        ip_address: str | None = None,
    ):

        print(f">>> AUDIT CALLED: {action} - {module}")

        audit = AuditLog(
            user_id=user_id,
            username=username,
            action=action,
            module=module,
            record_id=record_id,
            description=description,
            ip_address=ip_address,
        )

        db.add(audit)
        db.commit()

        print(">>> AUDIT SAVED")

        return audit
