from crewai import Agent, Task
from langchain.tools import Tool
from langchain_openai import ChatOpenAI
from app.tools.logs import LogTools
from typing import Dict, Any

class LogCrewAgent:
    """CrewAI-based Log Analysis Agent"""
    
    def __init__(self):
        self.log_tools = LogTools()
        
        self.tools = self.log_tools.get_all_tools()
        
        self.agent = Agent(
            role='Log Analysis Specialist',
            goal='Extract meaningful insights and detect anomalies from system logs',
            backstory="""You are a forensic data analyst specialized in system logs. 
            You can find the needle in the haystack, correlating events across multiple 
            services to identify root causes of errors and latent issues.""",
            tools=self.tools,
            verbose=True,
            llm=ChatOpenAI(model="gpt-4", temperature=0.1)
        )
        
    def create_task(self, context: Dict[str, Any]) -> Task:
        return Task(
            description=f"Analyze the following log data for errors and patterns: {context}",
            agent=self.agent,
            expected_output="Log analysis report with identified anomalies and root causes"
        )
