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
        # Legacy support or remove if switching entirely to CrewAI
        if hasattr(self, 'coordinator'):
             return await self.coordinator.execute()
        return {}
        
    def update_from_crew_result(self, result: Dict[str, Any]):
        """Update state based on CrewAI orchestration result"""
        timestamp = datetime.now().isoformat()
        
        # 1. Update activity log
        self.agent_activities.append({
            "agent": "Orchestrator",
            "action": result.get("status", "UNKNOWN"),
            "timestamp": timestamp,
            "details": str(result.get("result", ""))[:100]
        })
        if len(self.agent_activities) > 30:
            self.agent_activities.pop(0)

        # 2. Update metrics history (try to parse from result or use raw)
        # Assuming result contains "monitoring_result" with metrics
        # For now, we'll just log generic activity, as parsing the string output of LLM is hard without structure
        
        # 3. Track incidents
        if result.get("status") == "ANOMALY_HANDLED":
            # Try to extract incident details
            self.security_events.append({
                "type": "Anomaly",
                "details": str(result.get("incident_result", "")),
                "timestamp": timestamp
            })

    def get_system_state(self):
        # Full list of agents
        agents_list = [
            {"name": "MonitoringAgent", "role": "System Monitor", "status": "Active", "type": "Monitoring"},
            {"name": "IncidentAgent", "role": "Incident Responder", "status": "Active", "type": "Incident"},
            {"name": "SecurityAgent", "role": "Security Guardian", "status": "Active", "type": "Security"},
            {"name": "PerformanceAgent", "role": "Performance Engineer", "status": "Active", "type": "Performance"},
            {"name": "CostAgent", "role": "FinOps Specialist", "status": "Active", "type": "Cost"},
            {"name": "LogAgent", "role": "Log Analyst", "status": "Active", "type": "Logging"},
            {"name": "DeploymentAgent", "role": "Release Manager", "status": "Active", "type": "Deployment"},
            {"name": "DatabaseAgent", "role": "DBA", "status": "Active", "type": "Database"},
            {"name": "CapacityAgent", "role": "Capacity Planner", "status": "Active", "type": "Capacity"},
            {"name": "CommunicationAgent", "role": "Comms Manager", "status": "Active", "type": "Communication"},
            {"name": "LearningAgent", "role": "Continuous Improvement", "status": "Active", "type": "Learning"},
            {"name": "NetworkAgent", "role": "Network Engineer", "status": "Active", "type": "Network"},
        ]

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
            "learning_kb_size": 0 # Placeholder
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
