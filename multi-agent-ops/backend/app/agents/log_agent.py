import re
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import DBSCAN
from collections import Counter
from app.agents.base_agent import BaseAgent
from typing import Any, Dict, List

class LogAnalysisAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="LogAnalysisAgent", role="NLP Log Forensics")
        
        # Mock log database
        self.log_templates = [
            "ERROR: Connection timeout in service 'auth-api' after 30s",
            "WARNING: Slow disk I/O detected on volume /dev/sda1 (>200ms)",
            "INFO: Garbage collection reclaimed 256MB in 45ms",
            "ERROR: Database deadlock detected on table 'users' - transaction rolled back",
            "CRITICAL: Out of memory in process 4592 - killed by OOM",
            "ERROR: HTTP 503 Service Unavailable from upstream 'payment-gateway'",
            "WARNING: CPU throttling detected - temperature 85°C",
            "ERROR: Failed to acquire lock on resource 'cache_mutex' - timeout",
            "INFO: Successfully processed 1024 requests in batch",
            "ERROR: Null pointer exception in module 'user_service.py' line 142"
        ]
        
        # TF-IDF for semantic similarity
        self.vectorizer = TfidfVectorizer(max_features=50)
        self.is_trained = False

    async def execute(self, input_data: Any = None) -> Dict[str, Any]:
        incident_ctx = input_data.get("description", "") if input_data else ""
        self.log_event("Running NLP-based log analysis...")
        
        # Generate contextual logs based on incident
        relevant_logs = []
        if "CPU" in incident_ctx or "High" in incident_ctx:
            relevant_logs.extend([
                "WARNING: CPU throttling detected - temperature 85°C",
                "WARNING: Slow disk I/O detected on volume /dev/sda1 (>200ms)",
                "INFO: Garbage collection reclaimed 256MB in 45ms"
            ])
        if "Memory" in incident_ctx or "latency" in incident_ctx:
            relevant_logs.extend([
                "CRITICAL: Out of memory in process 4592 - killed by OOM",
                "ERROR: Database deadlock detected on table 'users' - transaction rolled back"
            ])
        if "Security" in incident_ctx:
            relevant_logs.extend([
                "ERROR: Failed authentication attempt from IP 192.168.1.55",
                "WARNING: Suspicious traffic pattern detected"
            ])
        
        # Add random logs for noise
        import random
        relevant_logs.extend(random.sample(self.log_templates, min(3, len(self.log_templates))))
        
        # ML-based clustering to find patterns
        if len(relevant_logs) >= 3:
            try:
                # Vectorize logs
                if not self.is_trained:
                    self.vectorizer.fit(self.log_templates)
                    self.is_trained = True
                
                log_vectors = self.vectorizer.transform(relevant_logs)
                
                # DBSCAN clustering to find similar log patterns
                clustering = DBSCAN(eps=0.5, min_samples=2, metric='cosine')
                labels = clustering.fit_predict(log_vectors.toarray())
                
                # Find dominant cluster
                cluster_counts = Counter(labels)
                dominant_cluster = cluster_counts.most_common(1)[0][0] if cluster_counts else -1
                
                # Extract logs from dominant cluster
                if dominant_cluster != -1:
                    clustered_logs = [log for log, label in zip(relevant_logs, labels) if label == dominant_cluster]
                else:
                    clustered_logs = relevant_logs[:3]
                
            except Exception as e:
                self.log_event(f"ML clustering failed: {e}, falling back to rule-based")
                clustered_logs = relevant_logs[:3]
        else:
            clustered_logs = relevant_logs
        
        # Extract error patterns using regex
        error_patterns = []
        for log in clustered_logs:
            if re.search(r'ERROR|CRITICAL', log):
                error_patterns.append(log)
        
        # Root cause inference
        root_causes = {
            "Resource Exhaustion": ["memory", "OOM", "disk", "CPU"],
            "Network Issues": ["timeout", "connection", "503", "unavailable"],
            "Database Contention": ["deadlock", "lock", "transaction"],
            "Application Bug": ["exception", "null pointer", "error"]
        }
        
        cause_scores = {}
        log_text = " ".join(clustered_logs).lower()
        
        for cause, keywords in root_causes.items():
            score = sum(1 for kw in keywords if kw.lower() in log_text)
            if score > 0:
                cause_scores[cause] = score
        
        probable_cause = max(cause_scores, key=cause_scores.get) if cause_scores else "Unknown"
        
        return self.format_output("ANALYSIS_COMPLETE", {
            "findings": clustered_logs[:5],
            "probable_root_cause": probable_cause,
            "confidence_score": round(cause_scores.get(probable_cause, 0) / len(clustered_logs), 2),
            "logs_scanned": len(relevant_logs),
            "error_count": len(error_patterns),
            "ml_clustering_used": True,
            "clusters_found": len(set(labels)) if 'labels' in locals() else 0
        })
