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
    def get(db: Session, device_id: int):

        return (
            db.query(Device)
            .filter(Device.id == device_id)
            .first()
        )

    @staticmethod
    def create(db: Session, data: dict):

        item = Device(**data)

        db.add(item)
        db.commit()
        db.refresh(item)

        return item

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

        db.delete(device)
        db.commit()