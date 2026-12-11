
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Numeric
from sqlalchemy.sql import func

from app.database.base import Base


class Payment(Base):

    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)

    transaction_id = Column(String(150), unique=True, nullable=True)

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    job_id = Column(Integer, ForeignKey("print_jobs.id"), unique=True, nullable=False)

    amount = Column(Numeric(10, 2), nullable=False)

    payment_method = Column(String(30), default="upi")

    payment_status = Column(String(30), default="pending")

    created_at = Column(DateTime(timezone=True), server_default=func.now())
  
