"""local merge heads after 1042 commit upstream pull

Revision ID: 803b7429f0de
Revises: 96096a3f1b9f, c3e8a1f5d702
Create Date: 2026-11-08 10:00:00.000000

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '803b7429f0de'
down_revision = ('96096a3f1b9f', 'c3e8a1f5d702')
branch_labels = None
depends_on = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
