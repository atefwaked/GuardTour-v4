from sqlalchemy.orm import Session

from models.alert import Alert


class AlertService:

    @staticmethod
    def create(
        db: Session,
        alert_type: str,
        title: str,
        message: str,
        severity: str = "Info",
    ):

        alert = Alert(
            alert_type=alert_type,
            title=title,
            message=message,
            severity=severity,
        )

        db.add(alert)
        db.commit()
        db.refresh(alert)

        return alert