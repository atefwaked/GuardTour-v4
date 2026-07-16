from datetime import datetime

from database.connection import SessionLocal
from models.alert import Alert


class AlertService:

    @staticmethod
    def create(
        db,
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

            created_at=datetime.utcnow(),

            is_read=False,

        )

        db.add(alert)

        db.commit()

        db.refresh(alert)

        return alert

    @staticmethod
    def latest(
        db,
        limit: int = 50,
    ):

        return (

            db.query(Alert)

            .order_by(Alert.created_at.desc())

            .limit(limit)

            .all()

        )

    @staticmethod
    def unread_count(db):

        return (

            db.query(Alert)

            .filter(Alert.is_read == False)

            .count()

        )

    @staticmethod
    def mark_read(
        db,
        alert_id: int,
    ):

        alert = db.get(
            Alert,
            alert_id,
        )

        if not alert:

            return None

        alert.is_read = True

        db.commit()

        return alert