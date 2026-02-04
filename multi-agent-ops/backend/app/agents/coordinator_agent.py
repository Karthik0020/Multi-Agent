from app.agents.base_agent import BaseAgent
from app.agents.monitoring_agent import MonitoringAgent
from app.agents.incident_agent import IncidentAgent
from app.agents.log_agent import LogAnalysisAgent
from app.agents.learning_agent import LearningAgent
from app.agents.security_agent import SecurityAgent
from app.agents.database_agent import DatabaseAgent
from app.agents.network_agent import NetworkAgent
from app.agents.deployment_agent import DeploymentAgent
from app.agents.ux_agent import UserExperienceAgent
from app.agents.predictive_agent import PredictiveAgent
from typing import Any, Dict, List

class CoordinatorAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="CoordinatorAgent", role="Orchestrator")
        self.agents = {
            "monitoring": MonitoringAgent(),
            "incident": IncidentAgent(),
            "log": LogAnalysisAgent(),
            "learning": LearningAgent(),
            "security": SecurityAgent(),
            "database": DatabaseAgent(),
            "network": NetworkAgent(),
            "deployment": DeploymentAgent(),
            "ux": UserExperienceAgent(),
            "predictive": PredictiveAgent()
        }
        self.active_incidents = []

    async def execute(self, input_data: Any = None) -> Dict[str, Any]:
        # 1. Gather Telemetry (Parallel)
        results = {}
        for name, agent in self.agents.items():
            if name != "incident" and name != "learning": # Reactive agents run later
                 results[name] = await agent.execute()

        # 2. Correlate Anomalies
        anomalies = []
        for name, res in results.items():
             if res["status"] in ["ANOMALY", "THREAT_DETECTED", "PERFORMANCE_ISSUE", "UNSTABLE", "DEGRADED"]:
                 if "issues" in res["result"]:
                     anomalies.extend(res["result"]["issues"])
                 if "events" in res["result"]:
                     anomalies.append(f"{len(res['result']['events'])} Security Events")

        plan = "MONITORING"
        incident_data = None

        # 3. React
        if anomalies:
            self.log_event(f"Detected anomalies: {len(anomalies)}")
            
            # Create Incident
            inc_res = await self.agents["incident"].execute({"issues": anomalies})
            incident_data = inc_res["result"]["incident"]
            
            # Deduplicate
            if not any(i['id'] == incident_data['id'] for i in self.active_incidents):
                self.active_incidents.append(incident_data)
            
            # Auto-Remediation
            if "High CPU" in str(anomalies):
                await self.agents["deployment"].execute({"command": "SCALE_UP"})
                plan = "SCALING_UP"
            
            # Analyze Logs
            log_res = await self.agents["log"].execute(incident_data)
            incident_data["logs"] = log_res["result"]["findings"]

            # Store Knowledge
            await self.agents["learning"].execute({
                "incident": incident_data,
                "resolution": plan
            })

            return self.format_output("INCIDENT_ACTIVE", {
                "incident": incident_data,
                "action_plan": plan
            })

        return self.format_output("SYSTEM_NORMAL", {
            "active_agents": len(self.agents),
            "telemetry_points": len(results)
        })
        
    def get_agent(self, name: str):
        return self.agents.get(name)

    def get_all_agents(self):
        return list(self.agents.values()) + [self]

    async def handle_chat(self, message: str) -> str:
        msg = message.lower()
        if "status" in msg:
            return f"System Online. {len(self.active_incidents)} Active Incidents."
        elif "deploy" in msg:
            return "Deployment Agent is standing by."
        return "I am the Coordinator. How can I assist?"
