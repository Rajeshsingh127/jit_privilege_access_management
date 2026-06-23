from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped,mapped_column, relationship

from app.db.base import Base

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(Integer,primary_key=True)
    username: Mapped[str] = mapped_column(String(120),unique=True)
    email:Mapped[str] = mapped_column(String(255),unique=True)
    hashed_pwd: Mapped[str] = mapped_column(String(255),nullable=False)
    role: Mapped[str] = mapped_column(String(20),nullable=False,default="USER")
    ##ORM mapping 
    access_requests = relationship(
        "AccessRequests",
        back_populates="user"
    )