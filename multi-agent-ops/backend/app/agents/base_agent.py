import abc
import json
import logging
from datetime import datetime
from typing import Any, Dict, Optional
from enum import Enum

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

class AgentHealth(Enum):
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    CRITICAL = "critical"
    OFFLINE = "offline"

class BaseAgent(abc.ABC):
    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role
        self.logger = logging.getLogger(self.name)
        
        # Health monitoring
        self.health_status = AgentHealth.HEALTHY
        self.error_count = 0
        self.last_execution_time = None
        self.execution_count = 0
        self.total_execution_time = 0.0
        
        # Performance metrics
        self.avg_execution_time = 0.0
        self.max_execution_time = 0.0
        self.min_execution_time = float('inf')
        
        # Circuit breaker pattern
        self.circuit_breaker_threshold = 5
        self.circuit_breaker_timeout = 60  # seconds
        self.circuit_open_time = None

    @abc.abstractmethod
    async def execute(self, input_data: Any = None) -> Dict[str, Any]:
        """Main logic for the agent"""
        pass

    def log_event(self, message: str, level: str = "INFO"):
        """Enhanced logging with levels"""
        if level == "ERROR":
            self.logger.error(f"[{datetime.now().isoformat()}] {message}")
            self.error_count += 1
        elif level == "WARNING":
            self.logger.warning(f"[{datetime.now().isoformat()}] {message}")
        else:
            self.logger.info(f"[{datetime.now().isoformat()}] {message}")

    def format_output(self, status: str, result: Any, metadata: Optional[Dict] = None) -> Dict[str, Any]:
        """Enhanced output with metadata"""
        output = {
            "agent": self.name,
            "role": self.role,
            "status": status,
            "result": result,
            "timestamp": datetime.now().isoformat(),
            "health": self.health_status.value,
            "execution_count": self.execution_count,
            "avg_execution_time_ms": round(self.avg_execution_time * 1000, 2)
        }
        
        if metadata:
            output["metadata"] = metadata
            
        return output

    def update_health_status(self):
        """Update agent health based on error rate"""
        if self.error_count > self.circuit_breaker_threshold:
            self.health_status = AgentHealth.CRITICAL
            self.circuit_open_time = datetime.now()
        elif self.error_count > 2:
            self.health_status = AgentHealth.DEGRADED
        else:
            self.health_status = AgentHealth.HEALTHY

    def is_circuit_open(self) -> bool:
        """Check if circuit breaker is open"""
        if self.circuit_open_time:
            elapsed = (datetime.now() - self.circuit_open_time).total_seconds()
            if elapsed > self.circuit_breaker_timeout:
                # Reset circuit breaker
                self.circuit_open_time = None
                self.error_count = 0
                self.health_status = AgentHealth.HEALTHY
                return False
            return True
        return False

    def record_execution_time(self, execution_time: float):
        """Track execution performance"""
        self.execution_count += 1
        self.total_execution_time += execution_time
        self.avg_execution_time = self.total_execution_time / self.execution_count
        self.max_execution_time = max(self.max_execution_time, execution_time)
        self.min_execution_time = min(self.min_execution_time, execution_time)
        self.last_execution_time = datetime.now()

    def get_health_report(self) -> Dict[str, Any]:
        """Get detailed health report"""
        return {
            "agent_name": self.name,
            "health_status": self.health_status.value,
            "error_count": self.error_count,
            "execution_count": self.execution_count,
            "avg_execution_time_ms": round(self.avg_execution_time * 1000, 2),
            "max_execution_time_ms": round(self.max_execution_time * 1000, 2),
            "min_execution_time_ms": round(self.min_execution_time * 1000, 2) if self.min_execution_time != float('inf') else 0,
            "last_execution": self.last_execution_time.isoformat() if self.last_execution_time else None,
            "circuit_breaker_open": self.is_circuit_open()
        }
