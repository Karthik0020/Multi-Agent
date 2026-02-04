from pydantic import BaseModel, Field
from datetime import datetime

class Metric(BaseModel):
    timestamp: datetime = Field(default_factory=datetime.now)
    cpu_usage: float
    memory_usage: float
    disk_usage: float
