from sqlalchemy.orm import Session

from models.system_setting import SystemSetting


class SystemSettingsService:

    @staticmethod
    def get_all(db: Session):
        settings = (
            db.query(SystemSetting)
            .order_by(SystemSetting.setting_key)
            .all()
        )

        return {
            item.setting_key: item.setting_value
            for item in settings
        }

    @staticmethod
    def get(db: Session, key: str):
        return (
            db.query(SystemSetting)
            .filter(SystemSetting.setting_key == key)
            .first()
        )

    @staticmethod
    def set(db: Session, key: str, value: str):

        setting = (
            db.query(SystemSetting)
            .filter(SystemSetting.setting_key == key)
            .first()
        )

        if setting:
            setting.setting_value = str(value)
        else:
            setting = SystemSetting(
                setting_key=key,
                setting_value=str(value),
            )
            db.add(setting)

        db.commit()

        return setting

    @staticmethod
    def update_many(db: Session, values: dict):

        for key, value in values.items():

            setting = (
                db.query(SystemSetting)
                .filter(SystemSetting.setting_key == key)
                .first()
            )

            if setting:
                setting.setting_value = str(value)
            else:
                db.add(
                    SystemSetting(
                        setting_key=key,
                        setting_value=str(value),
                    )
                )

        db.commit()

        return True