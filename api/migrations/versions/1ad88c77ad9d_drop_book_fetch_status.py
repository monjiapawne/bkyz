"""drop_book_fetch_status

Revision ID: 1ad88c77ad9d
Revises: 8cbb4454ce34
Create Date: 2026-12-01 23:50:00.000000

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '1ad88c77ad9d'
down_revision = '8cbb4454ce34'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table('books', schema=None) as batch_op:
        batch_op.drop_column('fetch_status')


def downgrade():
    with op.batch_alter_table('books', schema=None) as batch_op:
        batch_op.add_column(sa.Column('fetch_status', sa.Enum('not_attempted', 'unreachable', 'timeout', 'not_found', 'http_error', 'invalid_format', 'unknown', 'ok', name='fetchstatus', native_enum=False, length=20), server_default='not_attempted', nullable=False))
