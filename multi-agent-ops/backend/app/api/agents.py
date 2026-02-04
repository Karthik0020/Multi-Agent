from fastapi import APIRouter, HTTPException
from app.services.agent_manager import AgentManager
from typing import Dict, List

router = APIRouter()
agent_manager = AgentManager()

@router.get("/")
async def get_agents():
    """Get all active agents"""
    return agent_manager.get_system_state()["agents"]

@router.get("/status")
async def get_agent_status():
    """Get detailed status of all agents"""
    state = agent_manager.get_system_state()
    return {
        "total_agents": len(state["agents"]),
        "agents": state["agents"],
        "learning_kb_size": state["learning_kb_size"]
    }

@router.get("/health")
async def get_agents_health():
    """Get health reports for all agents"""
    coordinator = agent_manager.coordinator
    health_reports = []
    
    # Get health from all agents
    for agent in coordinator.get_all_agents():
        health_reports.append(agent.get_health_report())
    
    return {
        "agents": health_reports,
        "overall_health": _calculate_overall_health(health_reports)
    }

@router.get("/{agent_name}/health")
async def get_agent_health(agent_name: str):
    """Get health report for specific agent"""
    coordinator = agent_manager.coordinator
    
    for agent in coordinator.get_all_agents():
        if agent.name == agent_name:
            return agent.get_health_report()
    
    raise HTTPException(status_code=404, detail=f"Agent {agent_name} not found")

@router.post("/{agent_name}/reset")
async def reset_agent_health(agent_name: str):
    """Reset agent health counters"""
    coordinator = agent_manager.coordinator
    
    for agent in coordinator.get_all_agents():
        if agent.name == agent_name:
            agent.error_count = 0
            agent.circuit_open_time = None
            agent.update_health_status()
            return {"status": "success", "message": f"Health reset for {agent_name}"}
    
    raise HTTPException(status_code=404, detail=f"Agent {agent_name} not found")

def _calculate_overall_health(health_reports: List[Dict]) -> str:
    """Calculate overall system health"""
    critical_count = sum(1 for r in health_reports if r["health_status"] == "critical")
    degraded_count = sum(1 for r in health_reports if r["health_status"] == "degraded")
    
    if critical_count > 0:
        return "critical"
    elif degraded_count > 2:
        return "degraded"
    else:
        return "healthy"
