
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, BigInteger
from sqlalchemy.sql import func

from app.database.base import Base


class Document(Base):

    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    job_id = Column(Integer, ForeignKey("print_jobs.id"), nullable=True)

    original_filename = Column(String(255), nullable=False)

    file_format = Column(String(20), nullable=False)

    storage_key = Column(String(500), nullable=False, unique=True)

    file_size = Column(BigInteger, nullable=False)

    upload_status = Column(String(30), default="uploaded")

    created_at = Column(DateTime(timezone=True), server_default=func.now())
  
