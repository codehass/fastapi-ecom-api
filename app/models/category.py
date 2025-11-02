from database import Base
from sqlalchemy import Integer, Column, String, datetime, DateTime, Float
from sqlalchemy.orm import relationship


class Category(Base):
    __tablename__ = "categories"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    description = Column(
        String,
    )
    created_at = Column(DateTime, default=datetime.utcnow)
    products = relationship("Product", back_populates="category")
