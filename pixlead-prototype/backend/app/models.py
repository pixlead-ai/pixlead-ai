# Database Models (SQLAlchemy style - for future PostgreSQL)

from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class LeadDB(Base):
    __tablename__ = "leads"

    id = Column(Integer, primary_key=True, index=True)
    company = Column(String(255), nullable=False)
    contact_name = Column(String(255))
    title = Column(String(255))
    email = Column(String(255))
    linkedin = Column(String(500))
    status = Column(String(50), default="New")
    score = Column(Integer, default=0)
    research_summary = Column(Text)
    personalized_email = Column(Text)
    email_sent = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class AgentLogDB(Base):
    __tablename__ = "agent_logs"

    id = Column(Integer, primary_key=True)
    agent = Column(String(100))
    action = Column(String(255))
    details = Column(Text)
    timestamp = Column(DateTime, default=datetime.utcnow)
