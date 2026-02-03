from sqlalchemy import Column, String, DateTime, Enum, ForeignKey, Table
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
import uuid
from src.core.database import Base

class UserRole(enum.Enum):
    OWNER = "OWNER"
    ADMIN = "ADMIN"
    MEMBER = "MEMBER"

# Association table
user_organizations = Table(
    'user_organizations',
    Base.metadata,
    Column('user_id', String, ForeignKey('users.id')),
    Column('organization_id', String, ForeignKey('organizations.id'))
)

class User(Base):
    __tablename__ = "users"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String, unique=True, nullable=False)
    name = Column(String)
    password_hash = Column(String, nullable=False)
    company = Column(String)
    role = Column(Enum(UserRole), default=UserRole.OWNER)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    organizations = relationship("Organization", secondary=user_organizations, back_populates="users")
    # chat_sessions = relationship("ChatSession", back_populates="user")
    # insights = relationship("Insight", back_populates="user")
