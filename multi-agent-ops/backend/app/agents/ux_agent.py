import random
from app.agents.base_agent import BaseAgent
from typing import Any, Dict

class UserExperienceAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="UserExperienceAgent", role="UX Defender")
        self.active_users = 450
    
    async def execute(self, input_data: Any = None) -> Dict[str, Any]:
        self.log_event("Measuring Core Web Vitals...")
        
        # Simulate active user fluctuation
        self.active_users += random.randint(-15, 20)
        if self.active_users < 100: self.active_users = 100
        
        # Web Vitals Simulation
        lcp = random.uniform(0.8, 3.0) # Good < 2.5
        fid = random.uniform(5, 150)   # Good < 100
        cls = random.uniform(0, 0.2)   # Good < 0.1
        error_rate = random.uniform(0, 1.5)
        
        # Degrade UX if system load is high (passed via input_data ideally, but simulating independently here)
        if random.random() > 0.9:
            lcp += 2.0
            error_rate += 3.0

        metrics = {
            "lcp": round(lcp, 2),
            "fid": int(fid),
            "cls": round(cls, 3),
            "active_users": self.active_users,
            "error_rate": round(error_rate, 2)
        }
        
        issues = []
        if lcp > 2.5: issues.append(f"Slow LCP: {lcp:.2f}s")
        if fid > 100: issues.append(f"High Input Delay: {fid}ms")
        if cls > 0.1: issues.append(f"Layout Shifts Detected: {cls}")
        if error_rate > 1.0: issues.append(f"High Error Rate: {error_rate}%")
        
        status = "DEGRADED" if issues else "OPTIMAL"
        
        return self.format_output(status, {"metrics": metrics, "issues": issues})
