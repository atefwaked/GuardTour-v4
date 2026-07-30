from logging.config import fileConfig

from alembic import context

from database.base import Base
from database.connection import engine

# ==========================
# Import ALL SQLAlchemy Models
# ==========================

from models.alert import Alert
from models.audit_log import AuditLog
from models.backup import Backup
from models.checkpoint import Checkpoint
from models.company import Company
from models.device import Device
from models.guard import Guard
from models.patrol_log import PatrolLog
from models.patrol_run import PatrolRun
from models.patrol_template import PatrolTemplate
from models.patrol_template_detail import PatrolTemplateDetail
from models.system_setting import SystemSetting
from models.user import User

# ===== RBAC =====
from models.role import Role
from models.permission import Permission
from models.user_role import UserRole
from models.role_permission import RolePermission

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
            compare_server_default=True,
        )

        with context.begin_transaction():
            context.run_migrations()


run_migrations_online()
