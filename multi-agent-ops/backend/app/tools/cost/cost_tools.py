from langchain.tools import Tool
from typing import List, Dict, Any
import random

class CostTools:
    """Comprehensive toolset for Cost Optimization Agent"""

    @staticmethod
    def analyze_total_spend(period: str = "current_month") -> str:
        """Analyze total spend for a specific period"""
        spend = random.randint(500, 5000)
        return f"Total Spend for {period}: ${spend}. Forecast: ${spend * 1.2}."

    @staticmethod
    def identify_idle_resources() -> str:
        """Identify resources with low utilization"""
        return "Idle Resources: i-12345678 (EC2) - < 1% CPU for 7 days. Suggestion: Stop or Terminate."

    @staticmethod
    def recommend_reserved_instances() -> str:
        """Recommendation for Reserved Instances"""
        return "Recommendation: Purchase 2 m5.large RIs. Potential Savings: $150/month."

    @staticmethod
    def check_spot_instance_opportunities() -> str:
        """Identify opportunities to use Spot Instances"""
        return "Spot Opportunity: Batch processing job 'LogAnalyzer' can migrate to Spot. Savings: 60%."

    @staticmethod
    def analyze_storage_costs() -> str:
        """Analyze storage costs (S3, EBS)"""
        return "Storage: S3 ($50), EBS ($120). Unattached Volumes: vol-0abc123 ($15/mo). Suggestion: Delete unattached volume."

    @staticmethod
    def forecast_spending() -> str:
        """Forecast future spending based on trends"""
        return "Forecast: Next month spend projected to increase by 5% due to data growth."

    @staticmethod
    def analyze_data_transfer_costs() -> str:
        """Analyze data transfer costs (egress/ingress)"""
        return "Data Transfer: $80/mo. High cross-region traffic detected between us-east-1 and eu-west-1."

    @staticmethod
    def get_cost_per_service() -> str:
        """Breakdown cost per service"""
        return "Breakdown: EC2 ($200), RDS ($150), S3 ($50), Lambda ($10)."

    @staticmethod
    def detect_spending_anomalies() -> str:
        """Detect spikes in spending"""
        return "Anomaly: 200% spike in Lambda costs yesterday due to recursive loop."

    @staticmethod
    def check_subscription_status() -> str:
        """Check status of subscriptions/contracts"""
        return "Subscriptions: Enterprise Support active. 3 RIs expiring in 30 days."

    @staticmethod
    def identify_oversized_instances() -> str:
        """Identify instances that are larger than needed"""
        return "Oversized: db-primary (r5.2xlarge). Avg CPU 10%. Suggest resize to r5.xlarge."

    @staticmethod
    def analyze_licensing_costs() -> str:
        """Analyze licensing costs"""
        return "Licensing: Windows Server ($500/mo). Suggest migration to Linux for $0 cost."

    @staticmethod
    def suggest_storage_tiering() -> str:
        """Suggest moving data to cheaper storage tiers"""
        return "Suggestion: Move 1TB of logs > 90 days old to S3 Glacier. Savings: $20/mo."

    @staticmethod
    def check_budget_alerts() -> str:
        """Check status of budget alerts"""
        return "Budget Alerts: 80% threshold reached for 'Dev Environment'."

    @staticmethod
    def analyze_lambda_costs() -> str:
        """Analyze AWS Lambda costs"""
        return "Lambda: Top function 'ImageResizer' costing $5/day. Optimize memory allocation."

    @staticmethod
    def check_long_running_jobs() -> str:
        """Check for expensive long running jobs"""
        return "Job 'WeeklyReport' ran for 24h (Avg 2h). Potential hang. Cost impact: Low."

    @staticmethod
    def analyze_backup_costs() -> str:
        """Analyze cost of snapshots and backups"""
        return "Backups: $200/mo. 500 snapshots found. Suggest retention policy update to 7 days."

    @staticmethod
    def get_cost_optimization_score() -> str:
        """Get an overall score for cost efficiency"""
        return "Optimization Score: 78/100 (Good). Potential optimizations found."

    @staticmethod
    def suggest_auto_scaling_policy() -> str:
        """Suggest improvements to auto-scaling"""
        return "Auto-scaling: Web tier logic 'CPU > 50%' is too aggressive. Suggest 'CPU > 70%'."

    @staticmethod
    def calculate_savings_plan_roi() -> str:
        """Calculate ROI for purchasing a Savings Plan"""
        return "Savings Plan: 1-year Compute Plan costs $1000 upfront, saves $3000/year. ROI: 200%."

    @staticmethod
    def breakdown_cost_by_tag(tag_key: str, tag_value: str) -> str:
        """Breakdown costs by resource tags"""
        return f"Cost for Tag {tag_key}={tag_value}: $150.45"

    def get_all_tools(self) -> List[Tool]:
        return [
            Tool(name="analyze_total_spend", func=self.analyze_total_spend, description="Analyze total spend"),
            Tool(name="identify_idle_resources", func=self.identify_idle_resources, description="Identify idle resources"),
            Tool(name="recommend_reserved_instances", func=self.recommend_reserved_instances, description="Recommend RIs"),
            Tool(name="check_spot_instance_opportunities", func=self.check_spot_instance_opportunities, description="Check Spot opportunities"),
            Tool(name="analyze_storage_costs", func=self.analyze_storage_costs, description="Analyze storage costs"),
            Tool(name="forecast_spending", func=self.forecast_spending, description="Forecast future spending"),
            Tool(name="analyze_data_transfer_costs", func=self.analyze_data_transfer_costs, description="Analyze data transfer costs"),
            Tool(name="get_cost_per_service", func=self.get_cost_per_service, description="Get cost breakdown"),
            Tool(name="detect_spending_anomalies", func=self.detect_spending_anomalies, description="Detect cost anomalies"),
            Tool(name="check_subscription_status", func=self.check_subscription_status, description="Check subscriptions"),
            Tool(name="identify_oversized_instances", func=self.identify_oversized_instances, description="Identify oversized instances"),
            Tool(name="analyze_licensing_costs", func=self.analyze_licensing_costs, description="Analyze licensing costs"),
            Tool(name="suggest_storage_tiering", func=self.suggest_storage_tiering, description="Suggest storage tiering"),
            Tool(name="check_budget_alerts", func=self.check_budget_alerts, description="Check budget alerts"),
            Tool(name="analyze_lambda_costs", func=self.analyze_lambda_costs, description="Analyze Lambda costs"),
            Tool(name="check_long_running_jobs", func=self.check_long_running_jobs, description="Check long running jobs"),
            Tool(name="analyze_backup_costs", func=self.analyze_backup_costs, description="Analyze backup costs"),
            Tool(name="get_cost_optimization_score", func=self.get_cost_optimization_score, description="Get optimization score"),
            Tool(name="suggest_auto_scaling_policy", func=self.suggest_auto_scaling_policy, description="Suggest auto-scaling policy"),
            Tool(name="calculate_savings_plan_roi", func=self.calculate_savings_plan_roi, description="Calculate Savings Plan ROI"),
            Tool(name="breakdown_cost_by_tag", func=self.breakdown_cost_by_tag, description="Breakdown cost by tag")
        ]
