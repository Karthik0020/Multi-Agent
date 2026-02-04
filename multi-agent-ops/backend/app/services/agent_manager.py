import asyncio
from typing import List, Dict, Any
from app.agents.coordinator_agent import CoordinatorAgent
from datetime import datetime

class AgentManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(AgentManager, cls).__new__(cls)
            cls._instance.coordinator = CoordinatorAgent()
            cls._instance.metrics_history: List[Dict] = []
            cls._instance.incidents: List[Dict] = []
            cls._instance.agent_activities: List[Dict] = []
            cls._instance.security_events: List[Dict] = []
            cls._instance.deployment_status: Dict = {}
            cls._instance.predictions: List[Dict] = []
        return cls._instance

    async def run_cycle(self):
        """Runs one coordination cycle and updates state"""
        # Execute Coordinator (which runs other agents)
        result = await self.coordinator.execute()
        
        # Access agents via the dictionary in coordinator
        agents = self.coordinator.agents
        mon_agent = agents["monitoring"]
        
        # Update metrics
        # We can either get them from the coordinator result or re-generate/fetch state
        mon_metrics = await mon_agent.generate_metrics()
        
        # Gather latest states from specific agents for dashboard history
        # Note: In a real system, we'd probably have the coordinator return this in the result
        # but for now we pull directly from the agents who maintain state.
        
        # Database Metrics
        db_res = await agents["database"].execute() 
        # Note: Calling execute() again might be redundant if Coordinator just ran it. 
        # Ideally Coordinator returns full state or we just read properties.
        # For simulation simplified: re-running lightweight checks is fine, or better:
        # access the agent's internal state if we exposed it. 
        # Let's assume execute returns the current snapshot and is idempotent-ish for this cycle.
        
        # UX Metrics
        ux_res = await agents["ux"].execute()
        
        # Compile comprehensive metrics
        full_metrics = {
            "timestamp": datetime.now().isoformat(), # ISO format for frontend parsing
            "name": datetime.now().strftime("%H:%M:%S"),
            **mon_metrics,
            "db_qps": db_res["result"].get("stats", {}).get("qps", 0) if "stats" in db_res.get("result", {}) else 0,
            "db_latency": db_res["result"].get("stats", {}).get("avg_latency", 0) if "stats" in db_res.get("result", {}) else 0,
            "ux_lcp": ux_res["result"].get("metrics", {}).get("lcp", 0) if "metrics" in ux_res.get("result", {}) else 0,
            "active_users": ux_res["result"].get("metrics", {}).get("active_users", 0) if "metrics" in ux_res.get("result", {}) else 0,
        }
        
        self.metrics_history.append(full_metrics)
        if len(self.metrics_history) > 50:
            self.metrics_history.pop(0)

        # Update activity log
        self.agent_activities.append({
            "agent": result["agent"],
            "action": result["status"],
            "timestamp": result["timestamp"],
            "details": str(result.get("result", ""))[:100]
        })
        if len(self.agent_activities) > 30:
            self.agent_activities.pop(0)

        # Track security events
        sec_res = await agents["security"].execute()
        if sec_res["status"] == "THREAT_DETECTED":
            events = sec_res["result"].get("events", [])
            for event in events:
                if isinstance(event, dict) and "type" in event:
                    self.security_events.append({
                        **event,
                        "timestamp": datetime.now().isoformat()
                    })
            if len(self.security_events) > 20:
                self.security_events = self.security_events[-20:]

        # Track deployment status
        dep_agent = agents["deployment"]
        self.deployment_status = {
            "version": dep_agent.current_version,
            "state": dep_agent.deployment_state,
            "progress": dep_agent.progress,
            "last_updated": datetime.now().isoformat()
        }

        # Track predictions
        pred_res = await agents["predictive"].execute({"current_load": mon_metrics.get("cpu_usage", 0)})
        if pred_res["status"] == "FORECAST_READY":
            self.predictions.append({
                "timestamp": datetime.now().isoformat(),
                **pred_res["result"]
            })
            if len(self.predictions) > 10:
                self.predictions.pop(0)

        # Add active incidents
        current_active = self.coordinator.active_incidents
        for inc in current_active:
             # Add if not exists
             if not any(i['id'] == inc['id'] for i in self.incidents):
                 self.incidents.append(inc)
            
        return result

    def get_system_state(self):
        # Dynamic agent list
        agents_list = []
        for agent in self.coordinator.get_all_agents():
            agents_list.append({
                "name": agent.name,
                "role": agent.role,
                "status": "Active" # In a real app, check healh
            })

        latest_metrics = self.metrics_history[-1] if self.metrics_history else {}

        return {
            "metrics": latest_metrics,
            "metrics_history": self.metrics_history,
            "incidents": self.incidents,
            "active_incidents": [i for i in self.incidents if i.get("status") != "Resolved"],
            "activity": self.agent_activities,
            "agents": agents_list,
            "security_events": self.security_events,
            "deployment": self.deployment_status,
            "predictions": self.predictions[-1] if self.predictions else None,
            "learning_kb_size": len(self.coordinator.agents["learning"].knowledge_base)
        }

    async def resolve_incident(self, incident_id: str):
        for inc in self.incidents:
            if inc.get("id") == incident_id:
                inc["status"] = "Resolved"
                inc["updated_at"] = datetime.now().isoformat()
                
                # Also update coordinator's active list
                self.coordinator.active_incidents = [i for i in self.coordinator.active_incidents if i['id'] != incident_id]
                return True
        return False

    async def trigger_deployment(self):
        return await self.coordinator.agents["deployment"].execute({"command": "DEPLOY_NEW_VERSION"})

    async def trigger_rollback(self):
        return await self.coordinator.agents["deployment"].execute({"command": "ROLLBACK"})
