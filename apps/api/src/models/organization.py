from sqlalchemy import Column, String, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid
from src.core.database import Base

class Organization(Base):
    __tablename__ = "organizations"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, nullable=False)
    industry = Column(String)
    size = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    users = relationship("User", secondary="user_organizations", back_populates="organizations")
    # integrations = relationship("Integration", back_populates="organization")
    # insights = relationship("Insight", back_populates="organization")
    # recommendations = relationship("Recommendation", back_populates="organization")
    # data_snapshots = relationship("DataSnapshot", back_populates="organization")
