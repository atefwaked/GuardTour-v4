from sqlalchemy import ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base


class PatrolTemplateDetail(Base):
    __tablename__ = "patrol_template_details"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    patrol_template_id: Mapped[int] = mapped_column(
        ForeignKey("patrol_templates.id"),
        nullable=False,
    )

    checkpoint_id: Mapped[int] = mapped_column(
        ForeignKey("checkpoints.id"),
        nullable=False,
    )

    sequence_no: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    expected_minutes: Mapped[int] = mapped_column(
        Integer,
        default=5,
    )

    checkpoint = relationship(
        "Checkpoint",
        lazy="joined",
    )
