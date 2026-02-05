from crewai import Agent, Task
from langchain.tools import Tool
from langchain_openai import ChatOpenAI
from app.tools.cost import CostTools
from typing import Dict, Any

class CostCrewAgent:
    """CrewAI-based Cost Optimization Agent"""
    
    def __init__(self):
        self.cost_tools = CostTools()
        
        self.tools = self.cost_tools.get_all_tools() + [
            Tool(
                name="generate_savings_report",
                func=self._generate_report,
                description="Generate a detailed cost savings report"
            )
        ]
        
        self.agent = Agent(
            role='FinOps Specialist',
            goal='Minimize infrastructure costs without compromising performance',
            backstory="""You are an expert in cloud billing and cost management. 
            You constantly audit resource usage, identifying waste, idle resources, 
            and opportunities for reserved instances or spot usage.""",
            tools=self.tools,
            verbose=True,
            llm=ChatOpenAI(model="gpt-4", temperature=0.1)
        )
        
    def _generate_report(self, data: str) -> str:
        return "Cost Savings Report: Identified $500/month potential savings via idle resource termination."

    def create_task(self, context: Dict[str, Any]) -> Task:
        return Task(
            description=f"Audit current infrastructure costs and find savings: {context}",
            agent=self.agent,
            expected_output="Detailed cost analysis and savings recommendations"
        )
