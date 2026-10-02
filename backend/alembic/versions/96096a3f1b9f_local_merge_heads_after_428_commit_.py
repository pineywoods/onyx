"""local merge heads after 428 commit upstream pull

Revision ID: 96096a3f1b9f
Revises: 69defdb3658e, b3e7c1d9a4f2
Create Date: 2026-10-02 09:50:00.000000

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '96096a3f1b9f'
down_revision = ('69defdb3658e', 'b3e7c1d9a4f2')
branch_labels = None
depends_on = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
