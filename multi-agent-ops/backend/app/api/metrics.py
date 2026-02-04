from fastapi import APIRouter
from app.services.agent_manager import AgentManager

router = APIRouter()
agent_manager = AgentManager()

@router.get("/")
async def get_metrics():
    """Get all metrics history"""
    return agent_manager.metrics_history

@router.get("/latest")
async def get_latest_metrics():
    """Get the most recent metrics"""
    state = agent_manager.get_system_state()
    return state["metrics"]

@router.get("/summary")
async def get_metrics_summary():
    """Get aggregated metrics summary"""
    state = agent_manager.get_system_state()
    metrics = state["metrics"]
    
    return {
        "system": {
            "cpu": metrics.get("cpu_usage", 0),
            "memory": metrics.get("memory_usage", 0),
            "disk": metrics.get("disk_usage", 0),
            "processes": metrics.get("active_processes", 0)
        },
        "network": {
            "throughput_in": metrics.get("network_throughput_in", 0),
            "throughput_out": metrics.get("network_throughput_out", 0)
        },
        "database": {
            "qps": metrics.get("db_qps", 0),
            "latency_ms": metrics.get("db_latency", 0)
        },
        "ux": {
            "lcp": metrics.get("ux_lcp", 0),
            "active_users": metrics.get("active_users", 0)
        }
    }
