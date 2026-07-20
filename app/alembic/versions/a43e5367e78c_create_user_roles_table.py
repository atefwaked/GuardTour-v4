"""create_user_roles_table

Revision ID: a43e5367e78c
Revises: ee504b4cc1c3
Create Date: 2026-07-19 20:28:53.211497

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = "a43e5367e78c"
down_revision: Union[str, Sequence[str], None] = "ee504b4cc1c3"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Create user_roles table only."""

    op.create_table(
        "user_roles",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("role_id", sa.Integer(), nullable=False),

        sa.ForeignKeyConstraint(
            ["user_id"],
            ["users.id"],
            ondelete="CASCADE",
        ),

        sa.ForeignKeyConstraint(
            ["role_id"],
            ["roles.id"],
            ondelete="CASCADE",
        ),

        sa.PrimaryKeyConstraint("id"),
    )

    op.create_index(
        "ix_user_roles_id",
        "user_roles",
        ["id"],
        unique=False,
    )


def downgrade() -> None:
    """Drop user_roles table only."""

    op.drop_index(
        "ix_user_roles_id",
        table_name="user_roles",
    )

    op.drop_table("user_roles")