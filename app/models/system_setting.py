from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from database.base import Base


class SystemSetting(Base):
    __tablename__ = "system_settings"

    id = Column(Integer, primary_key=True, index=True)

    setting_key = Column(String(100), unique=True, nullable=False)

    setting_value = Column(String(500), nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )
