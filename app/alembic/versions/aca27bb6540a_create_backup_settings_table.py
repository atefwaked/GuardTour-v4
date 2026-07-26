"""create_backup_settings_table

Revision ID: aca27bb6540a
Revises: 9e423776d04c
Create Date: 2026-07-25 15:23:35.529320
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "aca27bb6540a"
down_revision: Union[str, Sequence[str], None] = "9e423776d04c"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "backup_settings",

        sa.Column(
            "id",
            sa.Integer(),
            primary_key=True,
        ),

        sa.Column(
            "enabled",
            sa.Boolean(),
            nullable=False,
            server_default=sa.text("false"),
        ),

        sa.Column(
            "frequency",
            sa.String(length=20),
            nullable=False,
            server_default="Daily",
        ),

        sa.Column(
            "backup_time",
            sa.Time(),
            nullable=False,
        ),

        sa.Column(
            "retention_count",
            sa.Integer(),
            nullable=False,
            server_default="30",
        ),

        sa.Column(
            "created_at",
            sa.DateTime(),
            server_default=sa.func.now(),
        ),

        sa.Column(
            "updated_at",
            sa.DateTime(),
            server_default=sa.func.now(),
        ),
    )

    op.execute(
        """
        INSERT INTO backup_settings
        (
            enabled,
            frequency,
            backup_time,
            retention_count
        )
        VALUES
        (
            FALSE,
            'Daily',
            '02:00',
            30
        )
        """
    )


def downgrade() -> None:
    op.drop_table("backup_settings")