# Database Connection (PostgreSQL)

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.pool import NullPool

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://pixlead_admin:ChangeMe123!@localhost:5432/pixlead"
)

engine = create_engine(
    DATABASE_URL,
    poolclass=NullPool,  # Better for serverless / Fargate
    echo=False
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    """Create tables if they don't exist"""
    from .models import LeadDB, AgentLogDB
    Base.metadata.create_all(bind=engine)
