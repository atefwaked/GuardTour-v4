from logging.config import fileConfig

from alembic import context

from database.base import Base
from database.connection import engine

# Import models
from models.user import User  # noqa: F401

from models.guard import Guard  # noqa: F401
config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata


def run_migrations_offline():
    raise NotImplementedError("Offline migrations are not supported.")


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