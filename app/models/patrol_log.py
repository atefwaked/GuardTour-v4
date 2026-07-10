from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column

from database.base import Base


class PatrolLog(Base):
    __tablename__ = "patrol_logs"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    patrol_run_id: Mapped[int] = mapped_column(
        ForeignKey("patrol_runs.id"),
        nullable=False,
    )

    checkpoint_id: Mapped[int] = mapped_column(
        ForeignKey("checkpoints.id"),
        nullable=False,
    )

    scan_time: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )

    sequence_no: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )