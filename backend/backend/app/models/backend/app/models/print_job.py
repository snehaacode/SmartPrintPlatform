
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.sql import func

from app.database.base import Base


class PrintJob(Base):

    __tablename__ = "print_jobs"

    id = Column(Integer, primary_key=True, index=True)

    job_code = Column(String(50), unique=True, nullable=False)

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    machine_id = Column(Integer, ForeignKey("machines.id"), nullable=False)

    document_name = Column(String(255), nullable=False)

    file_format = Column(String(20), nullable=False)

    print_type = Column(String(20), default="bw")

    copies = Column(Integer, default=1)

    total_pages = Column(Integer, nullable=False)

    paper_size = Column(String(20), default="A4")

    print_status = Column(String(30), default="pending")

    created_at = Column(DateTime(timezone=True), server_default=func.now())
  
