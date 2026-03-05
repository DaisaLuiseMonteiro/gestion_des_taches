from sqlalchemy import Column, String, Enum as SQLEnum, DateTime, ForeignKey
from enum import Enum
from sqlalchemy.orm import relationship
from database import Base
import uuid
from datetime import datetime

def generate_uuid():
    return str(uuid.uuid4())

class StatusTask(str, Enum):  
    ACTIVATE = "activate"
    PENDING = "pending"
    TERMINATE = "terminate"
    UPDATED = "updated" 

class Task(Base):
    __tablename__ = "tasks"

    id = Column(String(36), primary_key=True, default=generate_uuid, index=True)
    title = Column(String(50)) 
    description = Column(String(255))
    status_task = Column(SQLEnum(StatusTask), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    deleted_at = Column(DateTime, nullable=True)
    
    user_id = Column(String(36), ForeignKey("users.id"), nullable=False, index=True)
    
    user = relationship("User", back_populates="tasks")
