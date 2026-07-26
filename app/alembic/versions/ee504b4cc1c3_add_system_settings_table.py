"""add system settings table

Revision ID: ee504b4cc1c3
Revises: 21080ff4ec37
Create Date: 2026-07-19 18:22:15.301383
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers
revision: str = "ee504b4cc1c3"
down_revision: Union[str, Sequence[str], None] = "21080ff4ec37"
branch_labels = None
depends_on = None


def upgrade() -> None:

    op.create_table(
        "system_settings",

        sa.Column("id", sa.Integer(), primary_key=True),

        sa.Column(
            "setting_key",
            sa.String(100),
            nullable=False,
            unique=True,
        ),

        sa.Column(
            "setting_value",
            sa.String(500),
            nullable=True,
        ),

        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
        ),

        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
        ),
    )

    op.create_index(
        "ix_system_settings_id",
        "system_settings",
        ["id"],
    )


def downgrade() -> None:

    op.drop_index(
        "ix_system_settings_id",
        table_name="system_settings",
    )

    op.drop_table("system_settings")