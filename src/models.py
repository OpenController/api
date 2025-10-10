from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, Boolean, JSON, Index
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    github_id = Column(Integer, unique=True, index=True, nullable=False)
    github_username = Column(String(255), unique=True, index=True, nullable=False)
    email = Column(String(255), nullable=True)
    avatar_url = Column(String(500), nullable=True)
    reputation = Column(Integer, default=0)
    is_verified = Column(Boolean, default=False)
    is_admin = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    mappings = relationship("Mapping", back_populates="author")
    votes = relationship("Vote", back_populates="user")
    reports = relationship("Report", back_populates="user")

class Controller(Base):
    __tablename__ = "controllers"
    
    id = Column(Integer, primary_key=True, index=True)
    vid = Column(String(6), nullable=False)  # e.g., "0x045e"
    pid = Column(String(6), nullable=False)  # e.g., "0x028e"
    name = Column(String(255), nullable=False)
    manufacturer = Column(String(255), nullable=True)
    image_url = Column(String(500), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    mappings = relationship("Mapping", back_populates="controller")
    
    # Composite index for fast VID/PID lookups
    __table_args__ = (
        Index('idx_vid_pid', 'vid', 'pid'),
    )

class Mapping(Base):
    __tablename__ = "mappings"
    
    id = Column(Integer, primary_key=True, index=True)
    controller_id = Column(Integer, ForeignKey("controllers.id"), nullable=False)
    author_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    version = Column(String(20), default="1.0")
    mapping_data = Column(JSON, nullable=False)  # Full JSON mapping
    description = Column(Text, nullable=True)
    reputation_score = Column(Integer, default=0, index=True)
    download_count = Column(Integer, default=0)
    is_verified = Column(Boolean, default=False)
    is_approved = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    controller = relationship("Controller", back_populates="mappings")
    author = relationship("User", back_populates="mappings")
    votes = relationship("Vote", back_populates="mapping")
    reports = relationship("Report", back_populates="mapping")

class Vote(Base):
    __tablename__ = "votes"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    mapping_id = Column(Integer, ForeignKey("mappings.id"), nullable=False)
    vote_type = Column(String(10), nullable=False)  # "up" or "down"
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="votes")
    mapping = relationship("Mapping", back_populates="votes")
    
    # Unique constraint: one vote per user per mapping
    __table_args__ = (
        Index('idx_user_mapping_vote', 'user_id', 'mapping_id', unique=True),
    )

class Report(Base):
    __tablename__ = "reports"
    
    id = Column(Integer, primary_key=True, index=True)
    mapping_id = Column(Integer, ForeignKey("mappings.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    reason = Column(String(50), nullable=False)  # "broken", "malicious", "duplicate"
    description = Column(Text, nullable=True)
    status = Column(String(20), default="pending")  # "pending", "resolved", "dismissed"
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    mapping = relationship("Mapping", back_populates="reports")
    user = relationship("User", back_populates="reports")