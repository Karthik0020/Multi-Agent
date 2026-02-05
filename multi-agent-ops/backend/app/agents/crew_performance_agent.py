from crewai import Agent, Task
from langchain.tools import Tool
from langchain_openai import ChatOpenAI
from app.tools.performance import PerformanceTools
from app.core.message_bus import message_bus
from typing import Dict, Any

class PerformanceCrewAgent:
    """CrewAI-based Performance Optimization Agent"""
    
    def __init__(self):
        self.performance_tools = PerformanceTools()
        
        self.tools = self.performance_tools.get_all_tools() + [
            Tool(
                name="recommend_optimization",
                func=self._recommend_optimization,
                description="Generate optimization recommendations based on analysis"
            )
        ]
        
        self.agent = Agent(
            role='Performance Optimization Engineer',
            goal='Ensure systems run efficiently with minimal latency and resource usage',
            backstory="""You are obsessed with speed and efficiency. You analyze code profiles, 
            database queries, and resource bottlenecks. You provide actionable recommendations 
            to developers and ops teams to speed up the application.""",
            tools=self.tools,
            verbose=True,
            llm=ChatOpenAI(model="gpt-4", temperature=0.1)
        )
        
    def _recommend_optimization(self, analysis_data: str) -> str:
        """Generate specific recommendation"""
        # Logic to parse analysis and suggest fix
        return f"Based on {analysis_data[:50]}..., recommend implementing Redis caching for frequently accessed data."

    def create_task(self, context: Dict[str, Any]) -> Task:
        return Task(
            description=f"Analyze system performance metrics and suggest optimizations: {context}",
            agent=self.agent,
            expected_output="Performance analysis report with optimization plan"
        )
