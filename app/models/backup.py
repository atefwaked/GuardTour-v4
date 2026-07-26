from sqlalchemy import Column, Integer, String, BigInteger, DateTime, Text
from sqlalchemy.sql import func

from database.base import Base


class Backup(Base):
    __tablename__ = "backups"

    id = Column(Integer, primary_key=True, index=True)

    file_name = Column(String(255), nullable=False)

    backup_type = Column(String(50), nullable=False)

    backup_path = Column(String(500), nullable=False)

    file_size = Column(BigInteger)

    status = Column(String(30), default="Completed")

    notes = Column(Text)

    created_by = Column(Integer)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )