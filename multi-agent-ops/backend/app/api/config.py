from fastapi import APIRouter, HTTPException
from app.models.agent_config import AgentConfig
from app.core.config_manager import agent_config_manager
from app.core.agent_factory import LLMAgentFactory

router = APIRouter()

@router.get("/config/{agent_name}")
async def get_agent_config(agent_name: str):
    """Get current configuration for an agent"""
    config = agent_config_manager.get_config(agent_name)
    if not config:
        raise HTTPException(status_code=404, detail="Agent configuration not found")
    return config

@router.post("/config/{agent_name}")
async def update_agent_config(agent_name: str, config: AgentConfig):
    """Update agent configuration"""
    agent_config_manager.update_config(agent_name, config)
    return {"status": "success", "message": f"Configuration updated for {agent_name}"}

@router.post("/generate")
async def generate_agent_config(description: str):
    """Generate agent configuration from natural language description"""
    config = await LLMAgentFactory.generate_config_from_description(description)
    return config
