from database import Base
from pydantic import Integer, Column, String, datetime, DateTime, Float


class Category(Base):
    __tablename__ = "categories"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    description = Column(
        String,
    )
    created_at = Column(DateTime, default=datetime.utcnow)
