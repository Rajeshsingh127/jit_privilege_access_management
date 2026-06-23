from datetime import datetime,timezone

from sqlalchemy import (String,Integer,DateTime,ForeignKey)

from sqlalchemy.orm import mapped_column,Mapped,relationship

from app.db.base import Base

class AccessRequests(Base): 
    __tablename__ = "access_requests"

    id: Mapped[int] = mapped_column(primary_key=True,)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"),nullable=False)
    resource_id: Mapped[int] = mapped_column(ForeignKey("resources.id"),nullable=False)
    reason: Mapped[str] = mapped_column(String(600), nullable=False)
    status: Mapped[str] = mapped_column(String(50), default="PENDING")
    requested_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now(timezone.utc))
    expires_at: Mapped[datetime] = mapped_column(DateTime, nullable=True)
    
    #ORM relations 
    user = relationship("User", back_populates="access_requests")
    resource = relationship("Resource", back_populates="access_requests")
    audit_logs = relationship("AuditLog",back_populates="access_requests")