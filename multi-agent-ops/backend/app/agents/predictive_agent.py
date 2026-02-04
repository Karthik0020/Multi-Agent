import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from collections import deque
from app.agents.base_agent import BaseAgent
from typing import Any, Dict

class PredictiveAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="PredictiveAgent", role="ML Forecaster")
        self.history = deque(maxlen=50)
        self.model = LinearRegression()
        self.poly_features = PolynomialFeatures(degree=2)
        self.is_trained = False

    async def execute(self, input_data: Any = None) -> Dict[str, Any]:
        current_load = input_data.get("current_load", 0) if input_data else 0
        self.history.append(current_load)
        
        if len(self.history) < 10:
            return self.format_output("COLLECTING_DATA", {
                "message": "Collecting baseline data for forecasting",
                "data_points": len(self.history)
            })

        self.log_event("Running polynomial regression forecast...")
        
        # Prepare training data
        X = np.array(range(len(self.history))).reshape(-1, 1)
        y = np.array(list(self.history))
        
        # Apply polynomial features for non-linear trends
        X_poly = self.poly_features.fit_transform(X)
        
        # Train model
        self.model.fit(X_poly, y)
        self.is_trained = True
        
        # Forecast next 5 time steps
        future_steps = 5
        future_X = np.array(range(len(self.history), len(self.history) + future_steps)).reshape(-1, 1)
        future_X_poly = self.poly_features.transform(future_X)
        predictions = self.model.predict(future_X_poly)
        
        # Calculate trend
        recent_avg = np.mean(list(self.history)[-5:])
        forecast_avg = np.mean(predictions)
        trend_change = forecast_avg - recent_avg
        
        if trend_change > 5:
            trend = "Rapidly Increasing"
        elif trend_change > 1:
            trend = "Increasing"
        elif trend_change < -5:
            trend = "Rapidly Decreasing"
        elif trend_change < -1:
            trend = "Decreasing"
        else:
            trend = "Stable"
        
        # Calculate R² score for confidence
        from sklearn.metrics import r2_score
        y_pred = self.model.predict(X_poly)
        confidence = r2_score(y, y_pred)
        
        return self.format_output("FORECAST_READY", {
            "predicted_load": round(float(predictions[0]), 2),
            "forecast_horizon": f"{future_steps * 5} minutes",
            "trend": trend,
            "trend_change": round(float(trend_change), 2),
            "confidence": f"{int(confidence * 100)}%",
            "r2_score": round(float(confidence), 3),
            "model_type": "Polynomial Regression (degree=2)"
        })
