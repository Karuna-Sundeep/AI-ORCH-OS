"""Enable pgvector extension.

Revision ID: 9c1f2d7a3b0e
Revises: None
Create Date: 2026-05-28
"""

from __future__ import annotations

from alembic import op

# revision identifiers, used by Alembic.
revision = "9c1f2d7a3b0e"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("CREATE EXTENSION IF NOT EXISTS vector;")


def downgrade() -> None:
    op.execute("DROP EXTENSION IF EXISTS vector;")

