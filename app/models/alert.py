from datetime import datetime

from sqlalchemy import Integer, String, DateTime, Boolean
from sqlalchemy.orm import Mapped, mapped_column

from database.base import Base


class Alert(Base):
    __tablename__ = "alerts"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    alert_type: Mapped[str] = mapped_column(
        String(50),
    )

    title: Mapped[str] = mapped_column(
        String(200),
    )

    message: Mapped[str] = mapped_column(
        String(500),
    )

    severity: Mapped[str] = mapped_column(
        String(20),
        default="Info",
    )

    is_read: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )