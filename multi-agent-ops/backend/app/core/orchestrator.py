from crewai import Crew, Process
from app.agents.crew_monitoring_agent import MonitoringCrewAgent
from app.agents.crew_incident_agent import IncidentCrewAgent
from app.agents.crew_security_agent import SecurityCrewAgent
from app.agents.crew_performance_agent import PerformanceCrewAgent
from app.agents.crew_cost_agent import CostCrewAgent
from app.agents.crew_log_agent import LogCrewAgent
from app.agents.crew_deployment_agent import DeploymentCrewAgent
from app.agents.crew_database_agent import DatabaseCrewAgent
from app.agents.crew_capacity_agent import CapacityCrewAgent
from app.agents.crew_communication_agent import CommunicationCrewAgent
from app.agents.crew_learning_agent import LearningCrewAgent
from app.agents.crew_network_agent import NetworkCrewAgent
from app.core.message_bus import message_bus
from typing import Dict, Any
import asyncio
import logging

logger = logging.getLogger(__name__)

class AgentOrchestrator:
    """Orchestrates multiple CrewAI agents with Redis communication"""
    
    def __init__(self):
        # Initialize all agents
        self.monitoring_agent = MonitoringCrewAgent()
        self.incident_agent = IncidentCrewAgent()
        self.security_agent = SecurityCrewAgent()
        self.performance_agent = PerformanceCrewAgent()
        self.cost_agent = CostCrewAgent()
        self.log_agent = LogCrewAgent()
        self.deployment_agent = DeploymentCrewAgent()
        self.database_agent = DatabaseCrewAgent()
        self.capacity_agent = CapacityCrewAgent()
        self.communication_agent = CommunicationCrewAgent()
        self.learning_agent = LearningCrewAgent()
        self.network_agent = NetworkCrewAgent()
        
        # Create core monitoring crew
        self.crew = Crew(
            agents=[
                self.monitoring_agent.agent,
                self.incident_agent.agent
            ],
            process=Process.sequential,
            verbose=True
        )
        
        self.is_listening = False
    
    async def start_monitoring_cycle(self, metrics: Dict[str, Any]):
        """Execute monitoring and incident response workflow"""
        try:
            # Create monitoring task
            monitoring_task = self.monitoring_agent.create_task(metrics)
            
            # Execute monitoring
            result = self.crew.kickoff(inputs={'metrics': metrics})
            
            logger.info(f"Monitoring result: {result}")
            
            # Check if anomaly detected
            if "ANOMALY_DETECTED" in str(result):
                # Create incident task
                incident_task = self.incident_agent.create_task({
                    'title': 'System Anomaly Detected',
                    'issues': [str(result)],
                    'agent': 'MonitoringAgent'
                })
                
                # Execute incident creation
                incident_result = self.crew.kickoff(inputs={'anomaly': result})
                logger.info(f"Incident created: {incident_result}")
                
                return {
                    "status": "ANOMALY_HANDLED",
                    "monitoring_result": str(result),
                    "incident_result": str(incident_result)
                }
            
            return {
                "status": "HEALTHY",
                "result": str(result)
            }
            
        except Exception as e:
            logger.error(f"Error in monitoring cycle: {str(e)}")
            return {"status": "ERROR", "error": str(e)}
    
    async def listen_to_redis_events(self):
        """Listen for inter-agent communication via Redis"""
        try:
            await message_bus.connect()
            await message_bus.subscribe(
                "agent:monitoring:alerts",
                "agent:incidents:new",
                "agent:coordination:requests"
            )
            
            self.is_listening = True
            logger.info("Started listening to Redis channels")
            
            async for message in message_bus.listen():
                await self._handle_redis_message(message)
                
        except Exception as e:
            logger.error(f"Error in Redis listener: {str(e)}")
            self.is_listening = False
    
    async def _handle_redis_message(self, message: Dict[str, Any]):
        """Handle incoming Redis messages"""
        channel = message['channel']
        data = message['data']
        
        logger.info(f"Received message on {channel}: {data}")
        
        if channel == "agent:monitoring:alerts":
            # Another monitoring agent detected anomaly
            logger.info(f"Processing alert from monitoring agent: {data}")
            
        elif channel == "agent:incidents:new":
            # New incident created
            logger.info(f"New incident notification: {data}")
            
        elif channel == "agent:coordination:requests":
            # Coordination request from another agent
            logger.info(f"Coordination request: {data}")
    
    async def publish_coordination_request(self, request: Dict[str, Any]):
        """Publish coordination request to other agents"""
        await message_bus.publish(
            channel="agent:coordination:requests",
            message=request
        )
    
    async def get_agent_state(self, agent_name: str) -> Dict[str, Any]:
        """Get agent state from Redis"""
        state = await message_bus.get_state(f"agent:state:{agent_name}")
        return state or {}
    
    async def save_agent_state(self, agent_name: str, state: Dict[str, Any]):
        """Save agent state to Redis"""
        await message_bus.set_state(f"agent:state:{agent_name}", state, ttl=3600)
        
    async def run_security_audit(self, target_scope: str = "FULL_SYSTEM"):
        """Trigger an on-demand security audit"""
        from crewai import Task
        
        audit_task = Task(
             description=f"Perform a comprehensive security audit on scope: {target_scope}. Check for open ports, analyze recent logs for attack patterns, and review active firewall rules. Return a detailed security report.",
             agent=self.security_agent.agent,
             expected_output="Security Audit Report with risk assessment and list of vulnerabilities found."
        )
        
        # Create a temporary crew for this specific single-agent task
        audit_crew = Crew(
            agents=[self.security_agent.agent],
            tasks=[audit_task],
            verbose=True
        )
        
        result = audit_crew.kickoff()
        
        return {
            "status": "COMPLETED",
            "report": result,
            "timestamp": "now"
        }
    
    async def shutdown(self):
        """Gracefully shutdown orchestrator"""
        self.is_listening = False
        await message_bus.disconnect()
        logger.info("Orchestrator shutdown complete")
