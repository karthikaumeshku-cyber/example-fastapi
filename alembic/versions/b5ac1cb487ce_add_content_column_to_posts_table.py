"""add content column to posts table

Revision ID: b5ac1cb487ce
Revises: 1c990c34599b
Create Date: 2025-08-17 15:09:06.868337

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b5ac1cb487ce'
down_revision: Union[str, Sequence[str], None] = '1c990c34599b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('posts',sa.Column('content',sa.String(),nullable=False))
    pass


def downgrade() -> None:
    op.drop_column('posts','content')
    pass
