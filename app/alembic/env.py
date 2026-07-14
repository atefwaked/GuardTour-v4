from logging.config import fileConfig

from alembic import context

from database.base import Base
from database.connection import engine

# استيراد جميع الـ Models حتى يراها Alembic
from models.company import Company
from models.guard import Guard
from models.user import User
from models.alert import Alert
from models.checkpoint import Checkpoint
from models.device import Device
from models.patrol_template import PatrolTemplate
from models.patrol_template_detail import PatrolTemplateDetail
from models.patrol_run import PatrolRun
from models.patrol_log import PatrolLog
config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata


def run_migrations_offline():
    raise RuntimeError("Offline migrations are not supported.")


def run_migrations_online():

    with engine.connect() as connection:

        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
        )

        with context.begin_transaction():
            context.run_migrations()


run_migrations_online()