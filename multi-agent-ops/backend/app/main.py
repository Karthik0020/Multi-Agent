from fastapi import FastAPI, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from app.api import agents, incidents, metrics, system, chat, config, websocket, workflows

# ... (imports)

from app.services.agent_manager import AgentManager
from app.core.telemetry import metrics_app
from app.api.websocket import manager as ws_manager

# Global instances
orchestrator = AgentOrchestrator()
agent_manager = AgentManager()

# Dependency Injection for API routers
app.state.orchestrator = orchestrator
app.state.agent_manager = agent_manager

app.mount("/metrics", metrics_app)

# ... (startup event)

from app.tools.monitoring.system_tools import MonitoringTools
import psutil

# ... (rest of imports)

# Global instances (existing)

monitoring_tools = MonitoringTools()

async def run_monitoring_loop():
    """Periodic monitoring cycle"""
    while True:
        try:
            # Run every 60 seconds (reduced to 10 for demo/testing responsiveness)
            await asyncio.sleep(10)
            
            logger.info("Starting scheduled monitoring cycle")
            
            # Fetch real system metrics
            cpu = psutil.cpu_percent()
            mem = psutil.virtual_memory().percent
            net = psutil.net_io_counters()
            # Calculate approx network usage (simplified)
            net_in = net.bytes_recv / 1024 / 1024 # MB
            
            # Count running processes
            proc_count = len(psutil.pids())

            real_metrics = {
                "cpu": cpu,
                "memory": mem,
                "network_in": round(net_in, 2),
                "processes": proc_count,
                 # Extra debug data
                "raw_io": str(monitoring_tools.get_network_io())
            }
            
            result = await orchestrator.start_monitoring_cycle(real_metrics)
            
            # Update agent manager state
            agent_manager.update_from_crew_result(result)
            
            # Broadcast update to frontend
            state = agent_manager.get_system_state()
            await ws_manager.broadcast({
                "type": "SYSTEM_UPDATE",
                "data": state
            })
            
        except Exception as e:
            logger.error(f"Error in monitoring loop: {e}")
            await asyncio.sleep(10)  # Wait before retrying

# Register API routers
app.include_router(system.router, prefix="/api/system", tags=["System"])
app.include_router(agents.router, prefix="/api/agents", tags=["Agents"])
app.include_router(incidents.router, prefix="/api/incidents", tags=["Incidents"])
app.include_router(metrics.router, prefix="/api/metrics", tags=["Metrics"])
app.include_router(chat.router, prefix="/api/chat", tags=["Chat"])
app.include_router(config.router, prefix="/api/config", tags=["Configuration"])
app.include_router(websocket.router, tags=["WebSocket"])
app.include_router(workflows.router, prefix="/api/workflows", tags=["Workflows"])

@app.get("/")
async def root():
    return {"message": "Multi-Agent AI Operations Center API is running"}
