from sqlalchemy.orm import Session

from models.permission import Permission


PERMISSIONS = [

    ("dashboard.view", "View Dashboard"),

    ("guards.view", "View Guards"),
    ("guards.create", "Create Guards"),
    ("guards.edit", "Edit Guards"),
    ("guards.delete", "Delete Guards"),

    ("companies.view", "View Companies"),
    ("companies.create", "Create Companies"),
    ("companies.edit", "Edit Companies"),
    ("companies.delete", "Delete Companies"),

    ("devices.view", "View Devices"),
    ("devices.create", "Create Devices"),
    ("devices.edit", "Edit Devices"),
    ("devices.delete", "Delete Devices"),

    ("checkpoints.view", "View Checkpoints"),
    ("checkpoints.create", "Create Checkpoints"),
    ("checkpoints.edit", "Edit Checkpoints"),
    ("checkpoints.delete", "Delete Checkpoints"),

    ("patrol_templates.view", "View Patrol Templates"),
    ("patrol_templates.create", "Create Patrol Templates"),
    ("patrol_templates.edit", "Edit Patrol Templates"),
    ("patrol_templates.delete", "Delete Patrol Templates"),

    ("reports.view", "View Reports"),

    ("users.view", "View Users"),
    ("users.create", "Create Users"),
    ("users.edit", "Edit Users"),
    ("users.delete", "Delete Users"),

    ("roles.view", "View Roles"),
    ("roles.create", "Create Roles"),
    ("roles.edit", "Edit Roles"),
    ("roles.delete", "Delete Roles"),

    ("permissions.view", "View Permissions"),
    ("permissions.edit", "Edit Permissions"),

    ("settings.view", "View Settings"),
    ("settings.edit", "Edit Settings"),
]


def seed_permissions(db: Session):

    for permission_name, description in PERMISSIONS:

        exists = (
            db.query(Permission)
            .filter(
                Permission.permission_name == permission_name
            )
            .first()
        )

        if not exists:

            db.add(
                Permission(
                    permission_name=permission_name,
                    description=description,
                )
            )

    db.commit()