"""add table person

Revision ID: 05a617400698
Revises: 24a4987ef259
Create Date: 2025-08-19 15:03:53.017385

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '05a617400698'
down_revision: Union[str, Sequence[str], None] = '24a4987ef259'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
            'person',
            sa.Column('id', sa.Integer, primary_key=True),
            sa.Column('name', sa.String(255), nullable=False),
            sa.Column('created_at', sa.DateTime, server_default=sa.func.now()),
            # Add more columns as needed
        )


def downgrade() -> None:
    op.drop_table('person')
