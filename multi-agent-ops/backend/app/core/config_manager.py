from app.core.agent_factory import LLMAgentFactory
from app.models.agent_config import AgentConfig
from app.agents.crew_monitoring_agent import MonitoringCrewAgent
from typing import Dict, Any

class AgentConfigManager:
    """Manages dynamic agent configurations"""
    
    def __init__(self):
        self.configs: Dict[str, AgentConfig] = {}
        self._load_default_configs()
    
    def _load_default_configs(self):
        """Load default agent configurations"""
        self.configs["MonitoringAgent"] = AgentConfig(
            role="Infrastructure Monitoring Specialist",
            goal="Detect system anomalies using machine learning and alert other agents",
            backstory="""You are an expert in system monitoring and anomaly detection.
            You use Isolation Forest algorithm to identify unusual patterns in CPU, memory,
            and network metrics. You communicate findings to other agents via Redis pub/sub.""",
            tools=["analyze_metrics", "publish_alert"],
            temperature=0.1
        )
        
        self.configs["IncidentAgent"] = AgentConfig(
            role="Incident Response Manager",
            goal="Efficiently triage, classify, and route incidents to specialist agents",
            backstory="""You are an expert in ITIL incident management with years of experience
            in SRE practices. You excel at quickly assessing incident severity and routing
            to the right specialist. You use Redis pub/sub to coordinate with other agents.""",
            tools=["create_incident", "assign_specialist", "notify_team"],
            temperature=0.1
        )
    
    def get_config(self, agent_name: str) -> AgentConfig:
        return self.configs.get(agent_name)
    
    def update_config(self, agent_name: str, new_config: AgentConfig):
        """Update agent configuration at runtime"""
        self.configs[agent_name] = new_config
        # In a real system, this would trigger a re-initialization of the agent
        
    def create_agent_from_config(self, agent_name: str):
        config = self.get_config(agent_name)
        if not config:
            raise ValueError(f"No configuration found for {agent_name}")
            
        # Map tool strings to actual tool functions
        # For this example, we'll reuse the tools defined in the wrapper classes
        # Ideally, we'd have a tool registry
        tools = [] 
        if agent_name == "MonitoringAgent":
            monitor_wrapper = MonitoringCrewAgent()
            tools = monitor_wrapper.tools
            
        return LLMAgentFactory.create_agent(config, tools)

agent_config_manager = AgentConfigManager()
