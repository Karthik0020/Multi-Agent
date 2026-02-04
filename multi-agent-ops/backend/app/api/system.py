from fastapi import APIRouter
from app.services.agent_manager import AgentManager

router = APIRouter()
agent_manager = AgentManager()

@router.get("/")
async def get_security_events():
    """Get all security events"""
    return agent_manager.security_events

@router.get("/deployment")
async def get_deployment_status():
    """Get current deployment status"""
    return agent_manager.deployment_status

@router.post("/deployment/trigger")
async def trigger_deployment():
    """Trigger a new deployment"""
    result = await agent_manager.trigger_deployment()
    return result

@router.post("/deployment/rollback")
async def trigger_rollback():
    """Trigger a rollback"""
    result = await agent_manager.trigger_rollback()
    return result

@router.get("/predictions")
async def get_predictions():
    """Get latest prediction"""
    state = agent_manager.get_system_state()
    return state["predictions"]

@router.get("/activity")
async def get_activity():
    """Get recent agent activity"""
    return agent_manager.agent_activities
