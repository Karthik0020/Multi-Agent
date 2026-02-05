from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Boolean, Text, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.base import Base

class Metric(Base):
    __tablename__ = "metrics"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    agent_name = Column(String, index=True)
    metric_name = Column(String, index=True)
    value = Column(Float)
    tags = Column(JSON)  # For extra metadata

class Incident(Base):
    __tablename__ = "incidents"

    id = Column(String, primary_key=True)  # UUID
    title = Column(String)
    description = Column(Text)
    severity = Column(String, index=True)  # Low, Medium, High, Critical
    status = Column(String, index=True)    # Open, Investigate, Resolved
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow)
    source_agent = Column(String)
    resolved_at = Column(DateTime, nullable=True)
    resolution_notes = Column(Text, nullable=True)

class AgentState(Base):
    __tablename__ = "agent_states"

    agent_name = Column(String, primary_key=True)
    health_status = Column(String)
    last_active = Column(DateTime, default=datetime.utcnow)
    error_count = Column(Integer, default=0)
    config = Column(JSON)
    active_task = Column(String, nullable=True)

class LogEntry(Base):
    __tablename__ = "logs"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    level = Column(String, index=True)
    source = Column(String, index=True)
    message = Column(Text)
    trace_id = Column(String, nullable=True, index=True)

class KnowledgeItem(Base):
    __tablename__ = "knowledge_items"

    id = Column(Integer, primary_key=True, index=True)
    topic = Column(String, index=True)
    content = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    embedding = Column(JSON, nullable=True)  # Store vector embedding if using pgvector
