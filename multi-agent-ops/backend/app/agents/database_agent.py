import numpy as np
from scipy.stats import chi2
from collections import deque
from app.agents.base_agent import BaseAgent
from typing import Any, Dict

class DatabaseAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="DatabaseAgent", role="Statistical DB Optimizer")
        self.connections = 45
        
        # Statistical process control for query latency
        self.latency_history = deque(maxlen=50)
        self.qps_history = deque(maxlen=50)

    async def execute(self, input_data: Any = None) -> Dict[str, Any]:
        self.log_event("Profiling database with statistical process control...")
        
        # Simulate traffic with realistic distributions
        self.connections += int(np.random.normal(0, 3))
        self.connections = max(10, min(100, self.connections))
        
        # QPS follows Poisson distribution
        qps = np.random.poisson(self.connections * 10)
        
        # Latency follows log-normal distribution (typical for DB queries)
        base_latency = 5 + (self.connections * 0.3)
        latency = np.random.lognormal(np.log(base_latency), 0.5)
        
        self.latency_history.append(latency)
        self.qps_history.append(qps)
        
        issues = []
        
        # Statistical Process Control (SPC) for latency
        if len(self.latency_history) >= 20:
            latency_array = np.array(list(self.latency_history))
            mean_latency = np.mean(latency_array)
            std_latency = np.std(latency_array)
            
            # Control limits (3-sigma)
            ucl = mean_latency + 3 * std_latency
            lcl = max(0, mean_latency - 3 * std_latency)
            
            if latency > ucl:
                issues.append(f"Latency exceeds UCL: {int(latency)}ms > {int(ucl)}ms")
        
        # Deadlock simulation with Poisson process
        deadlock_count = np.random.poisson(0.1)
        if deadlock_count > 0:
            issues.append(f"{deadlock_count} Deadlocks detected")
        
        # Cache hit ratio with Beta distribution
        cache_hit = np.random.beta(9, 1)  # Skewed towards high hit rates
        if cache_hit < 0.85:
            issues.append(f"Low Cache Hit Ratio: {cache_hit:.2f}")
        
        stats_data = {
            "active_connections": self.connections,
            "qps": int(qps),
            "avg_latency_ms": round(float(latency), 2),
            "deadlocks": int(deadlock_count),
            "cache_hit_ratio": round(float(cache_hit), 3),
            "latency_std": round(float(np.std(list(self.latency_history))), 2) if len(self.latency_history) > 1 else 0,
            "statistical_control": {
                "mean": round(float(np.mean(list(self.latency_history))), 2) if len(self.latency_history) > 0 else 0,
                "ucl": round(float(ucl), 2) if 'ucl' in locals() else None,
                "lcl": round(float(lcl), 2) if 'lcl' in locals() else None
            }
        }
        
        status = "PERFORMANCE_ISSUE" if issues else "HEALTHY"
        
        return self.format_output(status, {
            "stats": stats_data,
            "issues": issues,
            "analysis_method": "SPC + Log-normal + Poisson + Beta distributions"
        })
