import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from collections import deque
from app.agents.base_agent import BaseAgent
from typing import Any, Dict, List

class LearningAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="LearningAgent", role="Adaptive Knowledge Base")
        self.knowledge_base: List[Dict] = []
        
        # ML components for incident classification
        self.incident_classifier = RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            random_state=42
        )
        self.scaler = StandardScaler()
        self.is_trained = False
        
        # Feature history for training
        self.training_data = deque(maxlen=100)
        self.training_labels = deque(maxlen=100)

    def _extract_features(self, incident: Dict) -> np.ndarray:
        """Extract numerical features from incident for ML"""
        features = []
        
        # Severity encoding
        severity_map = {"Low": 1, "Medium": 2, "High": 3, "Critical": 4}
        features.append(severity_map.get(incident.get("severity", "Low"), 1))
        
        # Description length (complexity indicator)
        features.append(len(incident.get("description", "")))
        
        # Number of issues
        issues_count = len(incident.get("description", "").split(","))
        features.append(issues_count)
        
        # Keyword presence (binary features)
        desc_lower = incident.get("description", "").lower()
        keywords = ["cpu", "memory", "network", "database", "security", "timeout"]
        for keyword in keywords:
            features.append(1 if keyword in desc_lower else 0)
        
        return np.array(features).reshape(1, -1)

    async def execute(self, input_data: Any = None) -> Dict[str, Any]:
        if not input_data:
            return self.format_output("IDLE", "No input")
        
        # Query mode
        if "query" in input_data:
            query = input_data["query"]
            hits = [k for k in self.knowledge_base if query.lower() in k["title"].lower()]
            return self.format_output("QUERY_RESULT", {"matches": hits[:3]})

        # Learning mode
        if "incident" in input_data:
            incident = input_data["incident"]
            resolution = input_data.get("resolution", "Manual Fix")
            
            entry = {
                "id": incident["id"],
                "title": incident["title"],
                "symptoms": incident["description"],
                "resolution": resolution,
                "severity": incident.get("severity", "Medium"),
                "timestamp": incident.get("created_at")
            }
            
            # Avoid duplicates
            if not any(k["id"] == entry["id"] for k in self.knowledge_base):
                self.knowledge_base.append(entry)
                self.log_event(f"Indexed incident {entry['id']} into Knowledge Graph")
                
                # Extract features for ML training
                features = self._extract_features(incident)
                
                # Label based on resolution success
                label = 1 if "success" in resolution.lower() or "scaling" in resolution.lower() else 0
                
                self.training_data.append(features[0])
                self.training_labels.append(label)
                
                # Train classifier when enough data
                if len(self.training_data) >= 10 and not self.is_trained:
                    X = np.array(list(self.training_data))
                    y = np.array(list(self.training_labels))
                    
                    # Normalize features
                    X_scaled = self.scaler.fit_transform(X)
                    
                    # Train Random Forest
                    self.incident_classifier.fit(X_scaled, y)
                    self.is_trained = True
                    self.log_event("Random Forest classifier trained on incident patterns")
                
                # Predict resolution success for new incidents
                prediction_confidence = None
                if self.is_trained:
                    X_scaled = self.scaler.transform(features)
                    prediction = self.incident_classifier.predict(X_scaled)[0]
                    prediction_proba = self.incident_classifier.predict_proba(X_scaled)[0]
                    prediction_confidence = {
                        "will_auto_resolve": bool(prediction),
                        "confidence": round(float(max(prediction_proba)), 3)
                    }
            
            return self.format_output("LEARNED", {
                "total_records": len(self.knowledge_base),
                "ml_model_trained": self.is_trained,
                "training_samples": len(self.training_data),
                "prediction": prediction_confidence
            })
            
        return self.format_output("IDLE", "Invalid Input")
