from crewai import Agent, Task, Crew
from langchain.tools import Tool
from langchain_openai import ChatOpenAI
from typing import Any, Dict, List
import numpy as np
from sklearn.ensemble import IsolationForest
from collections import deque
from app.core.message_bus import message_bus

from app.tools.monitoring import MonitoringTools

class MonitoringCrewAgent:
    """CrewAI-based Monitoring Agent with ML capabilities"""
    
    def __init__(self):
        self.history = deque(maxlen=100)
        self.anomaly_detector = IsolationForest(
            contamination=0.1,
            n_estimators=100,
            random_state=42
        )
        self.is_trained = False
        
        # Initialize comprehensive toolset
        monitoring_tools = MonitoringTools()
        
        # Define tools for the agent
        self.tools = monitoring_tools.get_all_tools() + [
            Tool(
                name="analyze_metrics",
                func=self._analyze_metrics,
                description="Analyze system metrics for anomalies using ML"
            ),
            Tool(
                name="publish_alert",
                func=self._publish_alert,
                description="Publish anomaly alert to other agents via Redis"
            )
        ]
        
        # Create CrewAI agent
        self.agent = Agent(
            role='Infrastructure Monitoring Specialist',
            goal='Detect system anomalies using machine learning and alert other agents',
            backstory="""You are an expert in system monitoring and anomaly detection.
            You use Isolation Forest algorithm to identify unusual patterns in CPU, memory,
            and network metrics. You communicate findings to other agents via Redis pub/sub.""",
            tools=self.tools,
            verbose=True,
            llm=ChatOpenAI(model="gpt-4", temperature=0.1)
        )
    
    def _analyze_metrics(self, metrics_data: str) -> str:
        """Analyze metrics using ML"""
        try:
            # Parse metrics (in real scenario, this comes from Prometheus)
            metrics = eval(metrics_data) if isinstance(metrics_data, str) else metrics_data
            
            feature_vector = [
                metrics.get('cpu', 0),
                metrics.get('memory', 0),
                metrics.get('network_in', 0) / 100,
                metrics.get('processes', 0) / 100
            ]
            
            self.history.append(feature_vector)
            
            # Train model if enough data
            if len(self.history) >= 20 and not self.is_trained:
                X = np.array(list(self.history))
                self.anomaly_detector.fit(X)
                self.is_trained = True
                return "Model trained successfully on baseline data"
            
            # Detect anomalies
            if self.is_trained:
                current_point = np.array([feature_vector])
                prediction = self.anomaly_detector.predict(current_point)
                score = -self.anomaly_detector.score_samples(current_point)[0]
                
                if prediction[0] == -1 and score > 0.5:
                    return f"ANOMALY_DETECTED: score={score:.3f}, metrics={metrics}"
                else:
                    return f"HEALTHY: score={score:.3f}"
            
            return "Collecting baseline data..."
            
        except Exception as e:
            return f"Error analyzing metrics: {str(e)}"
    
    async def _publish_alert(self, alert_data: str) -> str:
        """Publish alert to Redis"""
        try:
            await message_bus.publish(
                channel="agent:monitoring:alerts",
                message={
                    "type": "anomaly_detected",
                    "data": alert_data,
                    "agent": "MonitoringAgent"
                }
            )
            return "Alert published successfully"
        except Exception as e:
            return f"Error publishing alert: {str(e)}"
    
    def create_task(self, metrics: Dict[str, Any]) -> Task:
        """Create a monitoring task"""
        return Task(
            description=f"""Analyze the following system metrics and detect anomalies:
            {metrics}
            
            If anomalies are detected:
            1. Calculate the anomaly score
            2. Publish an alert to other agents via Redis
            3. Provide recommendations for remediation
            """,
            agent=self.agent,
            expected_output="Analysis result with anomaly detection status and recommendations"
        )
