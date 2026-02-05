from crewai import Agent, Task
from langchain.tools import Tool
from langchain_openai import ChatOpenAI
from app.tools.network import NetworkTools
from typing import Dict, Any

class NetworkCrewAgent:
    """CrewAI-based Network Agent"""
    
    def __init__(self):
        self.network_tools = NetworkTools()
        
        self.tools = self.network_tools.get_all_tools()
        
        self.agent = Agent(
            role='Network Reliability Engineer',
            goal='Monitor and optimize network connectivity and security',
            backstory="""You ensure the packets keep flowing. You diagnose connectivity issues, 
            monitor bandwidth, analyze traffic patterns, and detect network-level attacks 
            like DDoS or unusual latency spikes.""",
            tools=self.tools,
            verbose=True,
            llm=ChatOpenAI(model="gpt-4", temperature=0.1)
        )
        
    def create_task(self, context: Dict[str, Any]) -> Task:
        return Task(
            description=f"Investigate the following network issues: {context}",
            agent=self.agent,
            expected_output="Network diagnostic report and remediation steps"
        )
