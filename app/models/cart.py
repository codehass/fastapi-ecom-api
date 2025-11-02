from database import Base
from sqlalchemy import Column, Integer, DateTime, datetime


class Cart(Base):
    __tablename__ = "name"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
