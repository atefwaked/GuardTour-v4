from database.connection import SessionLocal
from models.alert import Alert


def create_alert(
    alert_type,
    title,
    message,
    severity="Info"
):

    db = SessionLocal()

    try:

        db.add(
            Alert(
                alert_type=alert_type,
                title=title,
                message=message,
                severity=severity,
            )
        )

        db.commit()

    finally:

        db.close()