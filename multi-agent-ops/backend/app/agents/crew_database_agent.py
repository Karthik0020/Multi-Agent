from crewai import Agent, Task
from langchain.tools import Tool
from langchain_openai import ChatOpenAI
from app.tools.database import DatabaseTools
from typing import Dict, Any

class DatabaseCrewAgent:
    """CrewAI-based Database Administrator Agent"""
    
    def __init__(self):
        self.db_tools = DatabaseTools()
        
        self.tools = self.db_tools.get_all_tools()
        
        self.agent = Agent(
            role='Senior DBA',
            goal='Maintain database health, performance, and integrity',
            backstory="""You are a database expert. You ensure optimal query performance, 
            manage backups, monitor replication lag, and scale database resources 
            to meet demand while preventing data loss.""",
            tools=self.tools,
            verbose=True,
            llm=ChatOpenAI(model="gpt-4", temperature=0.1)
        )
        
    def create_task(self, context: Dict[str, Any]) -> Task:
        return Task(
            description=f"Perform the following database administration tasks: {context}",
            agent=self.agent,
            expected_output="Database operation report and health status"
        )
