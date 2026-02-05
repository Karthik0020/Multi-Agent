from crewai import Agent, Task
from langchain.tools import Tool
from langchain_openai import ChatOpenAI
from app.tools.security import SecurityTools
from app.core.message_bus import message_bus
from typing import Dict, Any, List
from collections import defaultdict
import uuid

class SecurityCrewAgent:
    """CrewAI-based Security Agent"""
    
    def __init__(self):
        self.blocked_ips = set()
        self.threat_scores = defaultdict(float)
        self.security_tools = SecurityTools()
        
        # Tools
        self.tools = self.security_tools.get_all_tools() + [
            Tool(
                name="assess_threat_level",
                func=self._assess_threat_level,
                description="Assess threat level based on event data"
            ),
            Tool(
                name="block_malicious_ip",
                func=self._block_ip,
                description="Block an IP address if threat score is high"
            ),
            Tool(
                name="publish_security_alert",
                func=self._publish_alert,
                description="Publish security alert to other agents"
            )
        ]
        
        self.agent = Agent(
            role='Chief Security Officer',
            goal='Protect the infrastructure from cyber threats and vulnerabilities',
            backstory="""You are a seasoned security expert. You constantly scan for vulnerabilities, 
            monitor logs for suspicious activity, and strictly enforce security policies. 
            You proactively block malicious actors and coordinate with the Incident team.""",
            tools=self.tools,
            verbose=True,
            llm=ChatOpenAI(model="gpt-4", temperature=0.1)
        )
        
    def _assess_threat_level(self, event_data: str) -> str:
        """Analyze event and calculate threat score"""
        try:
            # Simple heuristic for demo
            score = 0
            if "SQL Injection" in event_data: score += 8
            if "XSS" in event_data: score += 5
            if "failed login" in event_data.lower(): score += 2
            
            return f"Threat Score: {score}. Level: {'CRITICAL' if score > 7 else 'HIGH' if score > 4 else 'LOW'}"
        except:
            return "Could not assess threat."

    def _block_ip(self, ip_address: str) -> str:
        """Block an IP"""
        self.blocked_ips.add(ip_address)
        return f"IP {ip_address} has been blocked."

    async def _publish_alert(self, alert_msg: str) -> str:
        """Publish alert via Redis"""
        try:
            await message_bus.publish(
                channel="agent:security:alerts",
                message={
                    "type": "security_threat",
                    "data": alert_msg,
                    "agent": "SecurityAgent"
                }
            )
            return "Alert published."
        except Exception as e:
            return f"Error: {str(e)}"

    def create_task(self, context: Dict[str, Any]) -> Task:
        return Task(
            description=f"Analyze the following security context and take action: {context}",
            agent=self.agent,
            expected_output="Security assessment report and list of actions taken"
        )
