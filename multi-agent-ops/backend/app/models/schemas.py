from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List, Dict, Any, Union

class Metric(BaseModel):
    timestamp: datetime = Field(default_factory=datetime.now)
    cpu_usage: float
    memory_usage: float
    disk_usage: float
    active_processes: int
    network_throughput_in: float
    network_throughput_out: float
    
class AgentState(BaseModel):
    name: str
    role: str
    status: str
    last_active: datetime = Field(default_factory=datetime.now)
    current_task: Optional[str] = None
    health_score: float = 100.0

class Incident(BaseModel):
    id: str
    title: str
    status: str
    severity: str
    description: str
    created_at: datetime
    updated_at: datetime
    assigned_agent: Optional[str]
    resolution_plan: Optional[str]
    root_cause: Optional[str]
    logs: List[str] = []
    
class ChatMessage(BaseModel):
    id: str
    sender: str
    content: str
    timestamp: datetime
    type: str = "text" # text, alert, system

class SystemHealth(BaseModel):
    status: str
    uptime: float
    active_incidents: int
    agent_health: Dict[str, str]
