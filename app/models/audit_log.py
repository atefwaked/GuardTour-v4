from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func

from database.base import Base


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, nullable=True)
    username = Column(String(100), nullable=True)

    action = Column(String(50), nullable=False)
    module = Column(String(100), nullable=False)

    record_id = Column(Integer, nullable=True)

    description = Column(Text, nullable=True)

    ip_address = Column(String(45), nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
