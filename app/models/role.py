from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from database.base import Base


class Role(Base):
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True, index=True)

    role_name = Column(
        String(50),
        unique=True,
        nullable=False
    )

    description = Column(
        String(200),
        nullable=True
    )

    users = relationship(
        "UserRole",
        back_populates="role",
        cascade="all, delete-orphan"
    )

    permissions = relationship(
        "RolePermission",
        back_populates="role",
        cascade="all, delete-orphan"
    )