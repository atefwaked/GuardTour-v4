"""create backups table

Revision ID: 9e423776d04c
Revises: a43e5367e78c
Create Date: 2026-07-24 21:31:20.190175
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "9e423776d04c"
down_revision: Union[str, Sequence[str], None] = "a43e5367e78c"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "backups",
        sa.Column("id", sa.Integer(), primary_key=True, nullable=False),
        sa.Column("file_name", sa.String(255), nullable=False),
        sa.Column("backup_type", sa.String(50), nullable=False),
        sa.Column("backup_path", sa.String(500), nullable=False),
        sa.Column("file_size", sa.BigInteger(), nullable=True),
        sa.Column(
            "status",
            sa.String(30),
            nullable=False,
            server_default="Completed",
        ),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column("created_by", sa.Integer(), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.func.now(),
        ),
    )

    op.create_index("ix_backups_id", "backups", ["id"])


def downgrade() -> None:
    op.drop_index("ix_backups_id", table_name="backups")
    op.drop_table("backups")
