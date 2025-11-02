from database import Base
from sqlalchemy import Column, Integer, String, DateTime, datetime, Float, ForeignKey
from sqlalchemy.orm import relationship


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    order_date = Column(DateTime, default=datetime.utcnow)
    status = Column(String(100))
    total_amount = Column(Float)

    # one to one relation Order and User
    user_id = Column(Integer, ForeignKey("users.id"))
    user = relationship("User", back_populates="orders")

    # one to one relation Order and Cart
    cart_id = Column(Integer, ForeignKey("carts.id"))
    cart = relationship("Cart", back_populates="order", uselist=False)

    # one to one relation Order and Payment
    # payment_id = Column()
