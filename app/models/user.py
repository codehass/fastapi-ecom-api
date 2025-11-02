from database import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String)
    email = Column(String, nullable=False, index=True)
    password_hash = Column(String)
    address = Column(String)
    orders = relationship("Order", back_populates="user")
