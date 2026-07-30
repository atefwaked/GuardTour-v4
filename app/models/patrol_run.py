from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base


class PatrolRun(Base):
    __tablename__ = "patrol_runs"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    patrol_template_id: Mapped[int] = mapped_column(
        ForeignKey("patrol_templates.id"),
        nullable=False,
    )

    guard_id: Mapped[int] = mapped_column(
        ForeignKey("guards.id"),
        nullable=False,
    )

    status: Mapped[str] = mapped_column(
        String(20),
        default="Pending",
    )

    started_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )

    patrol = relationship(
        "PatrolTemplate",
        foreign_keys=[patrol_template_id],
        lazy="joined",
    )

    guard = relationship(
        "Guard",
        foreign_keys=[guard_id],
        lazy="joined",
    )
