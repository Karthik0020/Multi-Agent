from typing import List, Optional
from pydantic import BaseModel, Field

class AgentConfig(BaseModel):
    role: str
    goal: str
    backstory: str
    temperature: float = 0.5
    model: str = "gpt-4"
    tools: List[str] = Field(default_factory=list)
    verbose: bool = True
    memory: bool = True

class AgentProfile(BaseModel):
    name: str
    config: AgentConfig
    status: str = "active"
    capabilities: List[str] = Field(default_factory=list)
