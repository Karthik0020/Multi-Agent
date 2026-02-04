import numpy as np
from scipy import stats
from collections import deque
from app.agents.base_agent import BaseAgent
from typing import Any, Dict

class NetworkAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="NetworkAgent", role="Statistical Traffic Analyzer")
        self.routes = ["us-east-1", "eu-west-1", "ap-south-1"]
        
        # Statistical anomaly detection using Z-score
        self.latency_history = {region: deque(maxlen=30) for region in self.routes}
        self.packet_loss_history = {region: deque(maxlen=30) for region in self.routes}

    async def execute(self, input_data: Any = None) -> Dict[str, Any]:
        self.log_event("Analyzing network mesh with statistical methods...")
        
        region_stats = {}
        issues = []
        anomalies_detected = []
        
        for region in self.routes:
            # Generate realistic metrics
            base_latency = {"us-east-1": 25, "eu-west-1": 45, "ap-south-1": 65}[region]
            latency = np.random.normal(base_latency, 8)
            loss = np.random.exponential(0.2)
            
            # Store in history
            self.latency_history[region].append(latency)
            self.packet_loss_history[region].append(loss)
            
            # Statistical anomaly detection using Z-score
            if len(self.latency_history[region]) >= 10:
                latency_array = np.array(list(self.latency_history[region]))
                z_score = np.abs(stats.zscore(latency_array))[-1]
                
                if z_score > 2.5:  # 2.5 standard deviations
                    anomalies_detected.append(f"{region}: Latency anomaly (Z-score: {z_score:.2f})")
                    issues.append(f"Statistical anomaly in {region}: {int(latency)}ms")
            
            # Packet loss detection
            if loss > 2.0:
                issues.append(f"High packet loss in {region}: {loss:.2f}%")
            
            region_stats[region] = {
                "latency_ms": int(latency),
                "packet_loss_pct": round(float(loss), 2),
                "latency_std": round(float(np.std(list(self.latency_history[region]))), 2) if len(self.latency_history[region]) > 1 else 0
            }
        
        # Global throughput with Poisson distribution
        throughput = int(np.random.poisson(2500))
        
        if throughput > 4500:
            issues.append("Network Bandwidth Saturation > 90%")
        
        status = "UNSTABLE" if issues else "STABLE"
        
        return self.format_output(status, {
            "regional_stats": region_stats,
            "global_throughput_mbps": throughput,
            "issues": issues,
            "statistical_anomalies": anomalies_detected,
            "analysis_method": "Z-score + Poisson distribution"
        })
