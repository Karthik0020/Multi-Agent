from crewai import Agent, Task
from langchain.tools import Tool
from langchain_openai import ChatOpenAI
from app.tools.learning import LearningTools
from typing import Dict, Any

class LearningCrewAgent:
    """CrewAI-based Learning & Adaptation Agent"""
    
    def __init__(self):
        self.learning_tools = LearningTools()
        
        self.tools = self.learning_tools.get_all_tools()
        
        self.agent = Agent(
            role='Continuous Improvement Lead',
            goal='Analyze past incidents to improve future system resilience',
            backstory="""You learn from every failure. You analyze incident reports, 
            identify patterns, update knowledge bases, and retrain ML models to ensure 
            the same mistake doesn't happen twice.""",
            tools=self.tools,
            verbose=True,
            llm=ChatOpenAI(model="gpt-4", temperature=0.1)
        )
        
    def create_task(self, context: Dict[str, Any]) -> Task:
        return Task(
            description=f"Analyze and extract learnings from: {context}",
            agent=self.agent,
            expected_output="Post-mortem analysis, KB updates, and improvement action items"
        )
