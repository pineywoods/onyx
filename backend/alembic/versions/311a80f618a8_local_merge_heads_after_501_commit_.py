"""local merge heads after 501 commit upstream pull

Revision ID: 311a80f618a8
Revises: 803b7429f0de, 170d8004af5b
Create Date: 2026-11-22 10:00:00.000000

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '311a80f618a8'
down_revision = ('803b7429f0de', '170d8004af5b')
branch_labels = None
depends_on = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
