from crewai import Agent, Task
from langchain.tools import Tool
from langchain_openai import ChatOpenAI
from app.tools.capacity import CapacityTools
from typing import Dict, Any

class CapacityCrewAgent:
    """CrewAI-based Capacity Planning Agent"""
    
    def __init__(self):
        self.capacity_tools = CapacityTools()
        
        self.tools = self.capacity_tools.get_all_tools()
        
        self.agent = Agent(
            role='Capacity Planner',
            goal='Forecast resource needs and plan scaling to prevent outages',
            backstory="""You look into the future of the infrastructure. By analyzing 
            historical trends and business growth, you predict when and where resources 
            limits will be hit and plan upgrades well in advance.""",
            tools=self.tools,
            verbose=True,
            llm=ChatOpenAI(model="gpt-4", temperature=0.1)
        )
        
    def create_task(self, context: Dict[str, Any]) -> Task:
        return Task(
            description=f"Analyze capacity and provide forecasts based on: {context}",
            agent=self.agent,
            expected_output="Capacity forecast report and scaling recommendations"
        )
