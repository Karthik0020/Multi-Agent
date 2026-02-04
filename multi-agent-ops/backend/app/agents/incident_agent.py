import uuid
from app.agents.base_agent import BaseAgent
from typing import Any, Dict

class IncidentAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="IncidentAgent", role="Incident Manager")
        self.severity_rules = {
            "Critical": ["Security", "Database", "Bandwidth"],
            "High": ["CPU", "Memory"],
            "Medium": ["Latency", "Disk"]
        }

    async def execute(self, input_data: Any = None) -> Dict[str, Any]:
        if not input_data or "issues" not in input_data:
            return self.format_output("IDLE", "No trigger")

        issues = input_data["issues"]
        self.log_event(f"Triaging issues: {issues}")
        
        # Determine Severity
        calc_severity = "Low"
        issue_str = str(issues)
        
        for sev, keywords in self.severity_rules.items():
            if any(k in issue_str for k in keywords):
                calc_severity = sev
                break
        
        incident_id = str(uuid.uuid4())[:8]
        incident = {
            "id": incident_id,
            "title": f"[{calc_severity}] Automated Alert: {len(issues)} Anomalies",
            "status": "Open",
            "severity": calc_severity,
            "description": f"Root Indicators: {', '.join(issues[:3])}...",
            "assigned_agent": self._assign_specialist(issues),
            "created_at": None # Added by schema default usually
        }

        return self.format_output("SUCCESS", {"incident": incident})

    def _assign_specialist(self, issues: list) -> str:
        s = str(issues)
        if "Security" in s or "IP" in s: return "SecurityAgent"
        if "Database" in s or "Query" in s: return "DatabaseAgent"
        if "Network" in s or "Latency" in s: return "NetworkAgent"
        if "Deployment" in s: return "DeploymentAgent"
        return "CoordinatorAgent"
