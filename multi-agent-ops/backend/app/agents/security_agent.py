import random
import hashlib
import time
from collections import defaultdict
from app.agents.base_agent import BaseAgent
from typing import Any, Dict, List

class SecurityAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="SecurityAgent", role="Advanced Security Guardian")
        
        # Threat intelligence
        self.blocked_ips = set()
        self.suspicious_ips = defaultdict(int)
        self.attack_signatures = {
            "sql_injection": r"(union|select|insert|drop|delete|update)\s",
            "xss": r"<script|javascript:|onerror=",
            "path_traversal": r"\.\./|\.\.\\",
            "command_injection": r";\s*(cat|ls|rm|wget|curl)"
        }
        
        # Rate limiting
        self.request_counts = defaultdict(list)
        self.rate_limit_threshold = 100  # requests per minute
        
        # Behavioral analysis
        self.normal_traffic_pattern = None
        self.traffic_history = []
        
        # Threat scoring
        self.threat_scores = defaultdict(float)

    async def execute(self, input_data: Any = None) -> Dict[str, Any]:
        start_time = time.time()
        
        try:
            if self.is_circuit_open():
                return self.format_output("CIRCUIT_OPEN", {
                    "message": "Security agent temporarily disabled"
                })
            
            self.log_event("Analyzing security perimeter with behavioral analysis...")
            
            events = []
            threat_level = "LOW"
            
            # 1. Intrusion Detection Simulation
            if random.random() > 0.85:
                attack_type = random.choice([
                    "SQL Injection", "XSS", "Brute Force", 
                    "Port Scan", "DDoS", "Path Traversal"
                ])
                source_ip = f"10.0.{random.randint(0,255)}.{random.randint(0,255)}"
                severity = "High" if attack_type in ["SQL Injection", "Brute Force", "DDoS"] else "Medium"
                
                # Calculate threat score
                threat_score = self._calculate_threat_score(attack_type, source_ip)
                self.threat_scores[source_ip] += threat_score
                
                event = {
                    "type": attack_type,
                    "source_ip": source_ip,
                    "severity": severity,
                    "target": "/api/v1/login",
                    "threat_score": round(threat_score, 2),
                    "timestamp": time.time()
                }
                events.append(event)
                
                # Auto-block logic with scoring
                if self.threat_scores[source_ip] > 10 and source_ip not in self.blocked_ips:
                    self.blocked_ips.add(source_ip)
                    events.append({
                        "action": "IP Blocked",
                        "ip": source_ip,
                        "reason": f"Threat score exceeded threshold: {self.threat_scores[source_ip]:.1f}"
                    })
                    self.log_event(f"Blocked IP {source_ip} (threat score: {self.threat_scores[source_ip]:.1f})")
                    threat_level = "HIGH"
                elif severity == "High":
                    self.suspicious_ips[source_ip] += 1
                    if self.suspicious_ips[source_ip] >= 3:
                        threat_level = "CRITICAL"
            
            # 2. Rate limiting detection
            current_time = time.time()
            if random.random() > 0.9:
                suspicious_ip = f"192.168.{random.randint(1,255)}.{random.randint(1,255)}"
                request_count = random.randint(80, 150)
                
                if request_count > self.rate_limit_threshold:
                    events.append({
                        "type": "Rate Limit Exceeded",
                        "source_ip": suspicious_ip,
                        "requests_per_minute": request_count,
                        "severity": "Medium"
                    })
            
            # 3. Port scan detection
            open_ports = random.randint(2, 5)
            if random.random() > 0.98:
                open_ports += random.randint(1, 3)
                events.append({
                    "type": "Unexpected Open Ports",
                    "ports": [22, 80, 443, 2222, 3306][:open_ports],
                    "severity": "Critical"
                })
                threat_level = "CRITICAL"
            
            # 4. Behavioral anomaly detection
            current_traffic = random.randint(100, 500)
            self.traffic_history.append(current_traffic)
            
            if len(self.traffic_history) > 20:
                self.traffic_history.pop(0)
                avg_traffic = sum(self.traffic_history) / len(self.traffic_history)
                
                if current_traffic > avg_traffic * 2:
                    events.append({
                        "type": "Traffic Anomaly",
                        "current": current_traffic,
                        "baseline": int(avg_traffic),
                        "deviation": f"+{int((current_traffic/avg_traffic - 1) * 100)}%",
                        "severity": "High"
                    })
                    threat_level = "HIGH"
            
            # 5. Generate security metrics
            security_metrics = {
                "total_blocked_ips": len(self.blocked_ips),
                "suspicious_ips_monitored": len(self.suspicious_ips),
                "threat_level": threat_level,
                "active_firewall_rules": 142 + len(self.blocked_ips),
                "events_detected": len(events)
            }
            
            # Update health based on threat level
            if threat_level == "CRITICAL":
                self.error_count += 2
            elif threat_level == "HIGH":
                self.error_count += 1
            else:
                self.error_count = max(0, self.error_count - 1)
            
            self.update_health_status()
            
            execution_time = time.time() - start_time
            self.record_execution_time(execution_time)
            
            if events:
                self.log_event(f"Security Alert: {len(events)} events detected, threat level: {threat_level}")
                return self.format_output("THREAT_DETECTED", {
                    "events": events,
                    "metrics": security_metrics,
                    "blocked_ips": list(self.blocked_ips)[-10:]  # Last 10
                }, metadata={
                    "threat_intelligence_db_size": len(self.threat_scores),
                    "behavioral_baseline_established": len(self.traffic_history) >= 20
                })
            
            return self.format_output("SECURE", {
                "metrics": security_metrics,
                "status": "All systems secure"
            })
            
        except Exception as e:
            self.log_event(f"Security analysis error: {str(e)}", "ERROR")
            self.update_health_status()
            return self.format_output("ERROR", {"error": str(e)})

    def _calculate_threat_score(self, attack_type: str, source_ip: str) -> float:
        """Calculate threat score based on attack type and history"""
        base_scores = {
            "SQL Injection": 5.0,
            "DDoS": 4.5,
            "Brute Force": 4.0,
            "XSS": 3.0,
            "Port Scan": 2.5,
            "Path Traversal": 3.5
        }
        
        score = base_scores.get(attack_type, 2.0)
        
        # Increase score for repeat offenders
        if source_ip in self.suspicious_ips:
            score *= (1 + self.suspicious_ips[source_ip] * 0.5)
        
        return score

    def unblock_ip(self, ip: str) -> bool:
        """Manually unblock an IP"""
        if ip in self.blocked_ips:
            self.blocked_ips.remove(ip)
            self.threat_scores[ip] = 0
            self.log_event(f"Manually unblocked IP: {ip}")
            return True
        return False
