from database import Base
from sqlalchemy import Column, Integer, Datetime, datetime, Float, String


class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, index=True)
    paymentDate = Column(Datetime, default=datetime.utcnow)
    amount = Column(Float, nullable=False)
    paymentMethod = Column(String)
