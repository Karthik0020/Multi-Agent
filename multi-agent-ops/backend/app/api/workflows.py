from fastapi import APIRouter, Request, HTTPException
from pydantic import BaseModel

router = APIRouter()

class SecurityAuditRequest(BaseModel):
    scope: str = "FULL_SYSTEM"

@router.post("/security/audit")
async def trigger_security_audit(request: Request, body: SecurityAuditRequest):
    """Trigger an immediate security audit workflow"""
    # Access orchestrator from app state (we will set this up in main.py)
    if not hasattr(request.app.state, "orchestrator"):
        raise HTTPException(status_code=500, detail="Orchestrator not initialized in app state")
        
    orchestrator = request.app.state.orchestrator
    
    result = await orchestrator.run_security_audit(target_scope=body.scope)
    
    return {
        "status": "success",
        "workflow": "security_audit",
        "data": result
    }
