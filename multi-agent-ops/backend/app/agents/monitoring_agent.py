import numpy as np
import random
from sklearn.ensemble import IsolationForest
from collections import deque
from datetime import datetime
import time
from app.agents.base_agent import BaseAgent
from typing import Any, Dict, List

class MonitoringAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="MonitoringAgent", role="ML-Powered System Observer")
        
        # State tracking with history
        self.state = {
            "cpu": 30.0,
            "memory": 40.0,
            "disk": 20.0,
            "net_in": 50.0,
            "net_out": 20.0,
            "processes": 120
        }
        
        # ML-based anomaly detection
        self.history = deque(maxlen=100)
        self.anomaly_detector = IsolationForest(
            contamination=0.1,
            random_state=42,
            n_estimators=100
        )
        self.is_trained = False
        self.trend = 0.0
        
        # Advanced features
        self.anomaly_threshold = 0.5
        self.consecutive_anomalies = 0
        self.baseline_metrics = None
        self.alert_cooldown = {}
        
        # Adaptive thresholds
        self.dynamic_thresholds = {
            "cpu": {"warning": 75, "critical": 90},
            "memory": {"warning": 80, "critical": 95}
        }

    async def execute(self, input_data: Any = None) -> Dict[str, Any]:
        start_time = time.time()
        
        try:
            # Check circuit breaker
            if self.is_circuit_open():
                self.log_event("Circuit breaker open, skipping execution", "WARNING")
                return self.format_output("CIRCUIT_OPEN", {
                    "message": "Agent temporarily disabled due to errors"
                })
            
            # Sophisticated random walk with momentum
            self.trend += np.random.normal(0, 0.3)
            self.trend = np.clip(self.trend, -2.0, 2.0)
            
            # Update metrics with realistic correlations
            cpu_noise = np.random.normal(0, 3.0)
            self.state["cpu"] = np.clip(
                self.state["cpu"] + self.trend + cpu_noise,
                5.0, 100.0
            )
            
            # Memory correlates with CPU (with lag)
            mem_correlation = 0.3 * self.trend
            self.state["memory"] = np.clip(
                self.state["memory"] + mem_correlation + np.random.normal(0, 1.5),
                10.0, 100.0
            )
            
            # Network traffic correlates with CPU load
            self.state["net_in"] = np.clip(
                self.state["net_in"] + (self.state["cpu"] * 0.8) + np.random.normal(0, 30),
                0.0, 5000.0
            )
            self.state["net_out"] = self.state["net_in"] * 0.4 + np.random.normal(0, 10)
            
            # Processes scale with CPU
            self.state["processes"] = int(self.state["cpu"] * 2.5 + 50)
            
            metrics = {
                "cpu_usage": round(float(self.state["cpu"]), 2),
                "memory_usage": round(float(self.state["memory"]), 2),
                "disk_usage": round(float(self.state["disk"]), 2),
                "network_throughput_in": round(float(self.state["net_in"]), 2),
                "network_throughput_out": round(float(self.state["net_out"]), 2),
                "active_processes": int(self.state["processes"])
            }
            
            # Store baseline on first run
            if self.baseline_metrics is None:
                self.baseline_metrics = metrics.copy()
            
            # Store in history for ML
            feature_vector = [
                metrics["cpu_usage"],
                metrics["memory_usage"],
                metrics["network_throughput_in"] / 100.0,
                metrics["active_processes"] / 100.0
            ]
            self.history.append(feature_vector)
            
            # ML-based anomaly detection
            issues = []
            anomaly_score = 0.0
            ml_anomaly_detected = False
            
            if len(self.history) >= 20:
                if not self.is_trained:
                    X = np.array(list(self.history))
                    self.anomaly_detector.fit(X)
                    self.is_trained = True
                    self.log_event("Anomaly detection model trained on baseline data")
                
                # Predict anomaly
                current_point = np.array([feature_vector])
                prediction = self.anomaly_detector.predict(current_point)
                anomaly_score = -self.anomaly_detector.score_samples(current_point)[0]
                
                if prediction[0] == -1 and anomaly_score > self.anomaly_threshold:
                    self.consecutive_anomalies += 1
                    if self.consecutive_anomalies >= 2:  # Require 2 consecutive anomalies
                        ml_anomaly_detected = True
                        issues.append(f"ML Anomaly Detected (score: {anomaly_score:.2f})")
                        self.log_event(f"Isolation Forest detected anomaly with score {anomaly_score:.2f}")
                else:
                    self.consecutive_anomalies = 0
            
            # Adaptive threshold detection
            if metrics["cpu_usage"] > self.dynamic_thresholds["cpu"]["critical"]:
                issues.append(f"Critical CPU Load: {metrics['cpu_usage']}%")
            elif metrics["cpu_usage"] > self.dynamic_thresholds["cpu"]["warning"]:
                issues.append(f"Warning: High CPU Usage: {metrics['cpu_usage']}%")
            
            if metrics["memory_usage"] > self.dynamic_thresholds["memory"]["critical"]:
                issues.append(f"Critical Memory Usage: {metrics['memory_usage']}%")
            
            # Trend analysis
            if len(self.history) >= 10:
                recent_cpu = [h[0] for h in list(self.history)[-10:]]
                cpu_trend = np.polyfit(range(10), recent_cpu, 1)[0]
                
                if cpu_trend > 2:
                    issues.append(f"Rapidly increasing CPU trend: +{cpu_trend:.1f}%/cycle")
            
            # Calculate deviation from baseline
            baseline_deviation = {}
            if self.baseline_metrics:
                for key in ["cpu_usage", "memory_usage"]:
                    deviation = abs(metrics[key] - self.baseline_metrics[key])
                    baseline_deviation[key] = round(deviation, 2)
            
            status = "ANOMALY" if issues else "HEALTHY"
            
            # Update health
            if ml_anomaly_detected or len(issues) > 2:
                self.error_count += 1
            else:
                self.error_count = max(0, self.error_count - 1)
            
            self.update_health_status()
            
            # Record execution time
            execution_time = time.time() - start_time
            self.record_execution_time(execution_time)
            
            return self.format_output(status, {
                "metrics": metrics,
                "issues": issues,
                "anomaly_score": round(float(anomaly_score), 3),
                "ml_model_trained": self.is_trained,
                "consecutive_anomalies": self.consecutive_anomalies,
                "baseline_deviation": baseline_deviation,
                "trend_coefficient": round(float(cpu_trend), 3) if 'cpu_trend' in locals() else 0
            }, metadata={
                "samples_collected": len(self.history),
                "dynamic_thresholds": self.dynamic_thresholds
            })
            
        except Exception as e:
            self.log_event(f"Execution error: {str(e)}", "ERROR")
            self.update_health_status()
            return self.format_output("ERROR", {"error": str(e)})

    async def generate_metrics(self):
        result = await self.execute()
        return result["result"].get("metrics", {})

    def adjust_thresholds(self, cpu_warning: float, cpu_critical: float):
        """Allow dynamic threshold adjustment"""
        self.dynamic_thresholds["cpu"]["warning"] = cpu_warning
        self.dynamic_thresholds["cpu"]["critical"] = cpu_critical
        self.log_event(f"Thresholds adjusted: CPU warning={cpu_warning}, critical={cpu_critical}")
