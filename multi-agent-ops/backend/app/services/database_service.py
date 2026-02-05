from app.db.session import AsyncSessionLocal
from app.models.sql_models import Metric, Incident, AgentState, LogEntry
from sqlalchemy import select
from typing import Dict, Any, List, Optional
from datetime import datetime

class DatabaseService:
    """Service for persistent storage interactions"""
    
    async def save_metrics_batch(self, metrics: List[Dict[str, Any]]):
        """Save a batch of metrics"""
        async with AsyncSessionLocal() as session:
            try:
                db_metrics = [
                    Metric(
                        agent_name=m['agent_name'],
                        metric_name=m['metric_name'],
                        value=m['value'],
                        tags=m.get('tags'),
                        timestamp=m.get('timestamp', datetime.utcnow())
                    ) for m in metrics
                ]
                session.add_all(db_metrics)
                await session.commit()
            except Exception as e:
                await session.rollback()
                print(f"Error saving metrics: {e}")

    async def save_incident(self, incident_data: Dict[str, Any]):
        """Create or update an incident"""
        async with AsyncSessionLocal() as session:
            try:
                stmt = select(Incident).where(Incident.id == incident_data['id'])
                result = await session.execute(stmt)
                incident = result.scalar_one_or_none()
                
                if not incident:
                    incident = Incident(
                        id=incident_data['id'],
                        title=incident_data.get('title'),
                        description=incident_data.get('description'),
                        severity=incident_data.get('severity'),
                        status=incident_data.get('status'),
                        source_agent=incident_data.get('source_agent'),
                        created_at=datetime.fromisoformat(incident_data.get('created_at')) if isinstance(incident_data.get('created_at'), str) else datetime.utcnow()
                    )
                    session.add(incident)
                else:
                    incident.status = incident_data.get('status', incident.status)
                    incident.updated_at = datetime.utcnow()
                    if incident_data.get('status') == 'Resolved':
                        incident.resolved_at = datetime.utcnow()
                        
                await session.commit()
            except Exception as e:
                await session.rollback()
                print(f"Error saving incident: {e}")

    async def update_agent_state(self, agent_name: str, state_data: Dict[str, Any]):
        """Update agent state"""
        async with AsyncSessionLocal() as session:
            try:
                stmt = select(AgentState).where(AgentState.agent_name == agent_name)
                result = await session.execute(stmt)
                agent = result.scalar_one_or_none()
                
                if not agent:
                    agent = AgentState(agent_name=agent_name)
                    session.add(agent)
                
                if 'health_status' in state_data:
                    agent.health_status = state_data['health_status']
                if 'error_count' in state_data:
                    agent.error_count = state_data['error_count']
                
                agent.last_active = datetime.utcnow()
                agent.config = state_data.get('config', agent.config)
                
                await session.commit()
            except Exception as e:
                await session.rollback()
                print(f"Error updating agent state: {e}")

    async def log_event(self, level: str, source: str, message: str, trace_id: str = None):
        """Log an event"""
        async with AsyncSessionLocal() as session:
            try:
                log = LogEntry(
                    level=level,
                    source=source,
                    message=message,
                    trace_id=trace_id
                )
                session.add(log)
                await session.commit()
            except Exception as e:
                # Fallback to console if DB fails
                print(f"Error saving log: {e}")
