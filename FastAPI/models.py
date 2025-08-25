from database import Base
from sqlalchemy import Column, Integer, String, Float, Boolean

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    category = Column(String, index=True)
    date = Column(String, index=True)
    description = Column(String, index=True)
    amount = Column(Float, nullable=False)
    currency = Column(String, nullable=False)
    is_income = Column(Boolean, default=True)