from sqlalchemy import (String,Integer,DateTime,ForeignKey)
from sqlalchemy.orm import (mapped_column,Mapped,relationship)
from app.db.base import Base
from datetime import datetime,timezone
class AuditLog(Base): 
    __tablename__ = "audit_log"
    id: Mapped[int] = mapped_column(primary_key=True)
    action: Mapped[str] = mapped_column(String(100),nullable=False)
    request_id: Mapped[int] = mapped_column(ForeignKey("access_requests.id"),nullable=False)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"),nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime,default=lambda : datetime.now(timezone.utc))

    access_requests = relationship("AccessRequests",
                                  back_populates="audit_logs"
                                  )
    
    user = relationship("User")