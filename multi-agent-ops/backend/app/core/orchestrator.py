from crewai import Crew, Process
from app.agents.crew_monitoring_agent import MonitoringCrewAgent
from app.agents.crew_incident_agent import IncidentCrewAgent
from app.core.message_bus import message_bus
from typing import Dict, Any
import asyncio
import logging

logger = logging.getLogger(__name__)

class AgentOrchestrator:
    """Orchestrates multiple CrewAI agents with Redis communication"""
    
    def __init__(self):
        # Initialize agents
        self.monitoring_agent = MonitoringCrewAgent()
        self.incident_agent = IncidentCrewAgent()
        
        # Create crew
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
    
    async def shutdown(self):
        """Gracefully shutdown orchestrator"""
        self.is_listening = False
        await message_bus.disconnect()
        logger.info("Orchestrator shutdown complete")
