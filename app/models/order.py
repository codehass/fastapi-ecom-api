from database import Base
from sqlalchemy import Column, Integer, String, DateTime, datetime, Float


class Order(Base):
    __tablename__ = "Orders"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, index=True)
    order_date = Column(DateTime, default=datetime.utcnow)
    status = Column(String(100))
    total_amount = Column(Float)
