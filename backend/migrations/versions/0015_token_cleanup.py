"""Let admins delete expired and revoked API tokens

Revision ID: 0015
Revises: 0014
Create Date: 2026-12-02
"""

from alembic import op

revision: str = "0015"
down_revision: str | None = "0014"
branch_labels: str | None = None
depends_on: str | None = None


def upgrade() -> None:
    op.execute("GRANT DELETE ON api_tokens TO casemgr_app")


def downgrade() -> None:
    op.execute("REVOKE DELETE ON api_tokens FROM casemgr_app")
