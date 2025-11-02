from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '7de00705bf30'
down_revision = 'beeb2ad7e480'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table('group', schema=None) as batch_op:
        batch_op.add_column(sa.Column('teacher_profile_id', sa.Integer(), nullable=True))
        batch_op.create_foreign_key(
            'fk_group_teacher_profile',
            'teacher_profile',
            ['teacher_profile_id'],
            ['id'],
            ondelete='CASCADE'
        )
        batch_op.create_unique_constraint('uq_group_teacher_profile_id', ['teacher_profile_id'])


def downgrade():
    with op.batch_alter_table('group', schema=None) as batch_op:
        batch_op.drop_constraint('uq_group_teacher_profile_id', type_='unique')
        batch_op.drop_constraint('fk_group_teacher_profile', type_='foreignkey')
        batch_op.drop_column('teacher_profile_id')
