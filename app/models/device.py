from sqlalchemy import Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Float, DateTime
from datetime import datetime

from database.base import Base


class Device(Base):
    __tablename__ = "devices"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    device_code: Mapped[str] = mapped_column(
        String(30),
        unique=True,
    )

    imei: Mapped[str] = mapped_column(
        String(50),
        unique=True,
    )

    android_id: Mapped[str] = mapped_column(
        String(100),
        unique=True,
    )

    model: Mapped[str] = mapped_column(
        String(100),
    )

    guard_id: Mapped[int | None] = mapped_column(
        ForeignKey("guards.id"),
        nullable=True,
    )

    battery: Mapped[int] = mapped_column(
        Integer,
        default=100,
    )

    is_online: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )
    guard = relationship(
        "Guard",
        lazy="joined",
    )

    latitude: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    longitude: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    last_seen: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

    last_ip: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    android_version: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True,
    )

    app_version: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True,
    )
