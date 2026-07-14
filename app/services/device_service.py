from sqlalchemy import or_
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from models.device import Device


class DeviceService:

    @staticmethod
    def get_all(db: Session):
        return (
            db.query(Device)
            .order_by(Device.id.desc())
            .all()
        )

    @staticmethod
    def search(db: Session, keyword: str):
        return (
            db.query(Device)
            .filter(
                or_(
                    Device.device_code.ilike(f"%{keyword}%"),
                    Device.imei.ilike(f"%{keyword}%"),
                    Device.android_id.ilike(f"%{keyword}%"),
                    Device.model.ilike(f"%{keyword}%"),
                )
            )
            .order_by(Device.id.desc())
            .all()
        )

    @staticmethod
    def get(db: Session, device_id: int):
        return (
            db.query(Device)
            .filter(Device.id == device_id)
            .first()
        )

    @staticmethod
    def create(db: Session, data: dict):

        device = Device(**data)

        db.add(device)
        db.commit()
        db.refresh(device)

        return device

    @staticmethod
    def update(
        db: Session,
        device: Device,
        data: dict,
    ):

        for key, value in data.items():
            setattr(device, key, value)

        db.commit()
        db.refresh(device)

        return device

    @staticmethod
    def delete(
        db: Session,
        device: Device,
    ):

        try:

            db.delete(device)
            db.commit()

            return True

        except IntegrityError:

            db.rollback()

            return False