from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List

class Incident(BaseModel):
    id: str
    title: str
    status: str  # "Open", "Investigating", "Resolved"
    severity: str # "Low", "Medium", "High", "Critical"
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    description: str
    assigned_agent: Optional[str] = None
    logs: List[str] = []
