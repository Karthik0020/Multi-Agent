from crewai import Agent, Task, Crew
from langchain.tools import Tool
from langchain_openai import ChatOpenAI
from typing import Any, Dict
import uuid
from datetime import datetime
from app.core.message_bus import message_bus

from app.tools.incident import IncidentTools

class IncidentCrewAgent:
    """CrewAI-based Incident Response Agent"""
    
    def __init__(self):
        self.severity_rules = {
            "Critical": ["security", "database", "outage", "down"],
            "High": ["cpu", "memory", "timeout", "latency"],
            "Medium": ["warning", "slow", "degraded"],
            "Low": ["info", "notice"]
        }
        
        # Initialize comprehensive toolset
        incident_tools = IncidentTools()
        
        # Define tools
        self.tools = incident_tools.get_all_tools() + [
            Tool(
                name="create_incident",
                func=self._create_incident,
                description="Create a new incident with severity classification"
            ),
            Tool(
                name="assign_specialist",
                func=self._assign_specialist,
                description="Assign incident to appropriate specialist agent"
            ),
            Tool(
                name="notify_team",
                func=self._notify_team,
                description="Send notifications via Redis to relevant agents"
            )
        ]
        
        # Create CrewAI agent
        self.agent = Agent(
            role='Incident Response Manager',
            goal='Efficiently triage, classify, and route incidents to specialist agents',
            backstory="""You are an expert in ITIL incident management with years of experience
            in SRE practices. You excel at quickly assessing incident severity and routing
            to the right specialist. You use Redis pub/sub to coordinate with other agents.""",
            tools=self.tools,
            verbose=True,
            llm=ChatOpenAI(model="gpt-4", temperature=0.1)
        )
    
    def _create_incident(self, incident_data: str) -> str:
        """Create incident from anomaly data"""
        try:
            data = eval(incident_data) if isinstance(incident_data, str) else incident_data
            
            # Calculate severity
            severity = self._calculate_severity(data.get('issues', []))
            
            incident = {
                "id": str(uuid.uuid4())[:8],
                "title": f"[{severity}] {data.get('title', 'System Anomaly')}",
                "severity": severity,
                "status": "Open",
                "description": str(data.get('issues', [])),
                "created_at": datetime.now().isoformat(),
                "source_agent": data.get('agent', 'Unknown')
            }
            
            return str(incident)
            
        except Exception as e:
            return f"Error creating incident: {str(e)}"
    
    def _calculate_severity(self, issues: list) -> str:
        """Calculate incident severity"""
        issue_text = " ".join(str(i) for i in issues).lower()
        
        for severity, keywords in self.severity_rules.items():
            if any(kw in issue_text for kw in keywords):
                return severity
        return "Low"
    
    def _assign_specialist(self, incident_data: str) -> str:
        """Assign to specialist agent"""
        try:
            incident = eval(incident_data) if isinstance(incident_data, str) else incident_data
            desc = incident.get('description', '').lower()
            
            if 'database' in desc or 'sql' in desc:
                return "DatabaseAgent"
            elif 'security' in desc or 'attack' in desc:
                return "SecurityAgent"
            elif 'network' in desc or 'latency' in desc:
                return "NetworkAgent"
            elif 'memory' in desc or 'cpu' in desc:
                return "PerformanceAgent"
            else:
                return "CoordinatorAgent"
                
        except Exception as e:
            return f"Error assigning specialist: {str(e)}"
    
    async def _notify_team(self, notification_data: str) -> str:
        """Send notification via Redis"""
        try:
            await message_bus.publish(
                channel="agent:incidents:new",
                message={
                    "type": "incident_created",
                    "data": notification_data,
                    "agent": "IncidentAgent"
                }
            )
            return "Notification sent successfully"
        except Exception as e:
            return f"Error sending notification: {str(e)}"
    
    def create_task(self, anomaly_alert: Dict[str, Any]) -> Task:
        """Create incident response task"""
        return Task(
            description=f"""Process the following anomaly alert and create an incident:
            {anomaly_alert}
            
            Steps:
            1. Create incident with appropriate severity classification
            2. Assign to the most suitable specialist agent
            3. Notify relevant team members via Redis
            4. Provide initial remediation recommendations
            """,
            agent=self.agent,
            expected_output="Incident creation result with assignment and notification status"
        )
