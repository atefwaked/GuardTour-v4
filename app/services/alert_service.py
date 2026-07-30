from datetime import datetime

from sqlalchemy.orm import Session

from models.alert import Alert
from models.device import Device
from models.patrol_run import PatrolRun


class AlertService:

    @staticmethod
    def create(
        db: Session,
        alert_type: str,
        title: str,
        message: str,
        severity: str = "Info",
        commit: bool = True,
    ) -> Alert:

        alert = Alert(
            alert_type=alert_type,
            title=title,
            message=message,
            severity=severity,
            created_at=datetime.utcnow(),
            is_read=False,
        )

        db.add(alert)

        if commit:
            db.commit()
            db.refresh(alert)

        return alert

    @staticmethod
    def latest(
        db: Session,
        limit: int = 50,
    ):

        return db.query(Alert).order_by(Alert.created_at.desc()).limit(limit).all()

    @staticmethod
    def unread_count(db: Session) -> int:

        return db.query(Alert).filter(Alert.is_read.is_(False)).count()

    @staticmethod
    def mark_read(
        db: Session,
        alert_id: int,
    ):

        alert = db.get(Alert, alert_id)

        if not alert:
            return None

        alert.is_read = True

        db.commit()

        return alert

    # ------------------------------------------------------------------
    # Alert Generators
    # ------------------------------------------------------------------

    @staticmethod
    def generate_system_alerts(db: Session):

        AlertService.generate_low_battery(db)
        AlertService.generate_offline_devices(db)

        db.commit()

    @staticmethod
    def generate_low_battery(db: Session):

        devices = db.query(Device).filter(Device.battery <= 20).all()

        for device in devices:

            exists = (
                db.query(Alert)
                .filter(
                    Alert.alert_type == "LOW_BATTERY",
                    Alert.is_read.is_(False),
                    Alert.title == f"Device {device.device_code}",
                )
                .first()
            )

            if exists:
                continue

            AlertService.create(
                db=db,
                alert_type="LOW_BATTERY",
                title=f"Device {device.device_code}",
                message=f"Battery level is {device.battery}%",
                severity="Warning",
                commit=False,
            )

    @staticmethod
    def generate_offline_devices(db: Session):

        devices = db.query(Device).filter(Device.is_online.is_(False)).all()

        for device in devices:

            exists = (
                db.query(Alert)
                .filter(
                    Alert.alert_type == "DEVICE_OFFLINE",
                    Alert.is_read.is_(False),
                    Alert.title == f"Device {device.device_code}",
                )
                .first()
            )

            if exists:
                continue

            AlertService.create(
                db=db,
                alert_type="DEVICE_OFFLINE",
                title=f"Device {device.device_code}",
                message="Device is offline.",
                severity="Critical",
                commit=False,
            )

    @staticmethod
    def generate_patrol_started(db: Session):
        """
        سيتم تنفيذها في المرحلة القادمة.
        """
        pass

    @staticmethod
    def generate_patrol_completed(db: Session):
        """
        سيتم تنفيذها في المرحلة القادمة.
        """
        pass

    @staticmethod
    def generate_missed_checkpoint(db: Session):
        """
        سيتم تنفيذها في المرحلة القادمة.
        """
        pass
