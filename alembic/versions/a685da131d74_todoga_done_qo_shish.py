"""Todoga done qo'shish

Revision ID: a685da131d74
Revises: 6a5a33901f42
Create Date: 2026-12-18 20:00:40.004614

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a685da131d74'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('todo', sa.Column('done', sa.Boolean(), default=False))
    op.execute('UPDATE todo SET done = false WHERE done is NULL')

def downgrade() -> None:
    op.drop_column('todo', 'done')
