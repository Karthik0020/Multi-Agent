from fastapi import APIRouter, HTTPException
from app.services.agent_manager import AgentManager
from typing import Dict

router = APIRouter()
agent_manager = AgentManager()

@router.get("/")
async def get_incidents():
    """Get all incidents"""
    return agent_manager.incidents

@router.get("/active")
async def get_active_incidents():
    """Get only active (unresolved) incidents"""
    return [i for i in agent_manager.incidents if i.get("status") != "Resolved"]

@router.get("/{incident_id}")
async def get_incident(incident_id: str):
    """Get specific incident by ID"""
    for inc in agent_manager.incidents:
        if inc.get("id") == incident_id:
            return inc
    raise HTTPException(status_code=404, detail="Incident not found")

@router.post("/resolve/{incident_id}")
async def resolve_incident(incident_id: str):
    """Mark an incident as resolved"""
    success = await agent_manager.resolve_incident(incident_id)
    if not success:
        raise HTTPException(status_code=404, detail="Incident not found")
    return {"status": "success", "incident_id": incident_id}

@router.get("/stats")
async def get_incident_stats():
    """Get incident statistics"""
    total = len(agent_manager.incidents)
    active = len([i for i in agent_manager.incidents if i.get("status") != "Resolved"])
    resolved = total - active
    
    severity_counts = {}
    for inc in agent_manager.incidents:
        sev = inc.get("severity", "Unknown")
        severity_counts[sev] = severity_counts.get(sev, 0) + 1
    
    return {
        "total": total,
        "active": active,
        "resolved": resolved,
        "by_severity": severity_counts
    }
