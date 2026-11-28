"""add redirect_uri to oauth_transactions

Revision ID: f7a8b9c0d1e2
Revises: e4f5a6b7c8d9
Create Date: 2026-11-28 20:25:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f7a8b9c0d1e2'
down_revision: Union[str, None] = 'e4f5a6b7c8d9'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    bind = op.get_bind()
    inspector = sa.inspect(bind)
    columns = {col['name'] for col in inspector.get_columns('oauth_transactions')}
    if 'redirect_uri' not in columns:
        with op.batch_alter_table('oauth_transactions', schema=None) as batch_op:
            batch_op.add_column(
                sa.Column('redirect_uri', sa.String(length=512), nullable=True)
            )


def downgrade() -> None:
    bind = op.get_bind()
    inspector = sa.inspect(bind)
    columns = {col['name'] for col in inspector.get_columns('oauth_transactions')}
    if 'redirect_uri' in columns:
        with op.batch_alter_table('oauth_transactions', schema=None) as batch_op:
            batch_op.drop_column('redirect_uri')
