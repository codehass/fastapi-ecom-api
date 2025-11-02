from database import Base
from sqlalchemy import Column, Integer, DateTime, datetime, ForeignKey
from sqlalchemy.orm import relationship


class Cart(Base):
    __tablename__ = "carts"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    order = relationship("Order", back_populates="cart", uselist=False)
