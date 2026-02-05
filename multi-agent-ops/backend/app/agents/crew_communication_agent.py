from crewai import Agent, Task
from langchain.tools import Tool
from langchain_openai import ChatOpenAI
from app.tools.communication import CommunicationTools
from typing import Dict, Any

class CommunicationCrewAgent:
    """CrewAI-based Communication Coordinator Agent"""
    
    def __init__(self):
        self.comm_tools = CommunicationTools()
        
        self.tools = self.comm_tools.get_all_tools()
        
        self.agent = Agent(
            role='Incident Communication Manager',
            goal='Ensure timely and clear communication during operations and incidents',
            backstory="""You are the voice of the operations team. You manage status pages, 
            send notifications to stakeholders, coordinate war rooms, and ensure everyone 
            is informed about system health and ongoing incidents.""",
            tools=self.tools,
            verbose=True,
            llm=ChatOpenAI(model="gpt-4", temperature=0.1)
        )
        
    def create_task(self, context: Dict[str, Any]) -> Task:
        return Task(
            description=f"Manage communication for the following event: {context}",
            agent=self.agent,
            expected_output="Communication log and status update confirmation"
        )
