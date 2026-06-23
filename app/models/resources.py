from sqlalchemy import String,Integer,Boolean
from sqlalchemy.orm import mapped_column,Mapped,relationship
from app.db.base import Base


class Resource(Base): 
    __tablename__ = "resources"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(
        String(100),
        unique= True,
        nullable=False 
    )

    description: Mapped[str] = mapped_column(
        String(500),
        nullable=True
    )
    is_active: Mapped[bool] = mapped_column(
        Boolean, 
        default=True
    )

    access_requests = relationship(
        "AccessRequests",
        back_populates="resource"
    )