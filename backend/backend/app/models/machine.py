
from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func

from app.database.base import Base


class Machine(Base):

    __tablename__ = "machines"

    id = Column(Integer, primary_key=True, index=True)

    machine_code = Column(String(50), unique=True, nullable=False)

    machine_name = Column(String(150), nullable=False)

    city = Column(String(100), nullable=False)

    address = Column(String(255), nullable=False)

    printer_brand = Column(String(100), nullable=True)

    connection_status = Column(String(30), default="offline")

    is_active = Column(Boolean, default=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
  
