from crewai import Agent
from langchain_openai import ChatOpenAI
from app.models.agent_config import AgentConfig
from app.core.message_bus import message_bus
import logging

logger = logging.getLogger(__name__)

class LLMAgentFactory:
    """Factory for creating LLM-configured agents"""
    
    @staticmethod
    def create_agent(config: AgentConfig, tools: list = None) -> Agent:
        """Create a CrewAI agent from configuration"""
        
        llm = ChatOpenAI(
            model=config.model,
            temperature=config.temperature
        )
        
        return Agent(
            role=config.role,
            goal=config.goal,
            backstory=config.backstory,
            verbose=config.verbose,
            allow_delegation=True,
            llm=llm,
            tools=tools or [],
            memory=config.memory
        )

    @staticmethod
    async def generate_config_from_description(description: str) -> AgentConfig:
        """Use LLM to generate agent configuration from a high-level description"""
        # In a real scenario, this would call an LLM to generate the config
        # For this implementation, we'll use a template-based approach or a mock
        
        # Real implementation would look like:
        # prompt = f"Generate a CrewAI agent configuration for: {description}"
        # response = await llm.apredict(prompt)
        # return parse_response(response)
        
        # Mock implementation for demonstration
        if "monitor" in description.lower():
            return AgentConfig(
                role="System Monitor",
                goal="Monitor system health and detect anomalies",
                backstory="Expert SRE with deep knowledge of distributed systems metrics.",
                tools=["analyze_metrics", "publish_alert"]
            )
        elif "security" in description.lower():
            return AgentConfig(
                role="Security Analyst",
                goal="Detect and respond to security threats",
                backstory="Senior Security Engineer vigilant against cyber threats.",
                tools=["analyze_logs", "block_ip"]
            )
        else:
            return AgentConfig(
                role="General Assistant",
                goal="Assist with operations tasks",
                backstory="Helpful AI assistant for general ops queries.",
            )
