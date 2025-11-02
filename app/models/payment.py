from database import Base
from sqlalchemy import Column, Integer, Datetime, datetime, Float, String
from sqlalchemy.orm import relationship


class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)

    # one to one Payment Order
    order_id = Column(Integer, index=True)
    payment = relationship("Order", back_populates="payment", uselist=False)
    paymentDate = Column(Datetime, default=datetime.utcnow)
    amount = Column(Float, nullable=False)
    paymentMethod = Column(String)
