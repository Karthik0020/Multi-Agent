from crewai import Agent, Task
from langchain.tools import Tool
from langchain_openai import ChatOpenAI
from app.tools.deployment import DeploymentTools
from typing import Dict, Any

class DeploymentCrewAgent:
    """CrewAI-based Deployment Coordinator Agent"""
    
    def __init__(self):
        self.deployment_tools = DeploymentTools()
        
        self.tools = self.deployment_tools.get_all_tools()
        
        self.agent = Agent(
            role='Release Manager',
            goal='Orchestrate safe and reliable software deployments',
            backstory="""You are responsible for the safe rollout of new software versions. 
            You manage pipelines, verify health checks, perform canary releases, and 
            execute rollbacks instantly if issues are detected.""",
            tools=self.tools,
            verbose=True,
            llm=ChatOpenAI(model="gpt-4", temperature=0.1)
        )
        
    def create_task(self, context: Dict[str, Any]) -> Task:
        return Task(
            description=f"Manage the deployment process described here: {context}",
            agent=self.agent,
            expected_output="Deployment execution log and final status report"
        )
