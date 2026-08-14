"""add search_job_id to leads

Revision ID: a1b2c3d4e5f6
Revises: bfb4b233e127
Create Date: 2026-08-14 01:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a1b2c3d4e5f6'
down_revision: Union[str, Sequence[str], None] = 'bfb4b233e127'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('leads', sa.Column('search_job_id', sa.Integer(), nullable=True))
    op.create_index(op.f('ix_leads_search_job_id'), 'leads', ['search_job_id'], unique=False)


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_index(op.f('ix_leads_search_job_id'), table_name='leads')
    op.drop_column('leads', 'search_job_id')