"""add users table

Revision ID: 41d56f383552
Revises: b5ac1cb487ce
Create Date: 2025-08-17 15:17:19.338814

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '41d56f383552'
down_revision: Union[str, Sequence[str], None] = 'b5ac1cb487ce'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table('users',sa.Column('id',sa.Integer(),nullable=False),
                  sa.Column('email',sa.String(),nullable=False),
                  sa.Column('password',sa.String(),nullable=False), 
                   sa.Column('created_at',sa.TIMESTAMP(timezone=True),server_default=sa.text('now()'),nullable=False),
                   sa.PrimaryKeyConstraint('id'),  sa.UniqueConstraint('email'))
    pass


def downgrade() -> None:
    op.drop_table('users')
    pass
