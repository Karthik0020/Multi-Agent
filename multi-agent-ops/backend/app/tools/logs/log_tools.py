from langchain.tools import Tool
from typing import List, Dict, Any
import random
import re
import os

class LogTools:
    """Comprehensive toolset for Log Analysis Agent"""

    @staticmethod
    def search_logs(keyword: str, file_path: str = "/var/log/syslog") -> str:
        """Search for a keyword in log files"""
        # Mock implementation for safety/file access
        return f"Found 15 occurrences of '{keyword}' in {file_path} (Mock results: [Error: {keyword} connection failed...])"

    @staticmethod
    def count_error_rate(period: str = "1h") -> str:
        """Count error rate in the last period"""
        return f"Error Rate ({period}): 0.05% (50 errors / 100k requests)."

    @staticmethod
    def extract_log_patterns() -> str:
        """Extract common patterns from recent logs"""
        return "Patterns: 1. 'Connection reset by peer' (20%), 2. 'Timeout waiting for DB' (10%)."

    @staticmethod
    def analyze_anomalies_in_logs() -> str:
        """Analyze logs for anomalies using ML (Mock result)"""
        return "Anomaly Detected: Unusual spike in '401 Unauthorized' logs between 02:00-02:05 UTC."

    @staticmethod
    def filter_logs_by_level(level: str = "ERROR") -> str:
        """Filter logs by severity level"""
        return f"Filtered {level} logs: Showing top 5... [CRITICAL] DB Down, [ERROR] API Timeout..."

    @staticmethod
    def tail_logs(lines: str = "10") -> str:
        """Get the last N lines of logs"""
        return f"Tail ({lines} lines): [INFO] Job Started... [INFO] Processing... [DONE] Success."

    @staticmethod
    def get_log_volume_stats() -> str:
        """Get statistics on log volume"""
        return "Log Volume: 50GB/day. Spike detected at 14:00 (5GB/hour)."

    @staticmethod
    def archive_old_logs(days: str = "30") -> str:
        """Archive logs older than N days"""
        return f"Archived: Compressed and moved logs older than {days} days to S3 bucket 'log-archive-1'."

    @staticmethod
    def parse_json_logs(field: str) -> str:
        """Parse JSON structured logs for a specific field"""
        return f"Parsed field '{field}': Values distribution [200: 80%, 404: 15%, 500: 5%]."

    @staticmethod
    def analyze_request_latency_from_logs() -> str:
        """Extract and analyze latency metrics from logs"""
        return "Latency Analysis: Avg 45ms. Max 1200ms seen in 'POST /checkout'."

    @staticmethod
    def identify_top_api_callers() -> str:
        """Identify top IP addresses or UserIDs calling APIs"""
        return "Top Callers: 192.168.1.5 (5000 reqs), User-123 (2000 reqs)."

    @staticmethod
    def check_log_retention_policy() -> str:
        """Check current log retention settings"""
        return "Retention Policy: Hot (7 days), Warm (30 days), Cold (1 year)."

    @staticmethod
    def validate_log_format_compliance() -> str:
        """Validate if logs meet the standard format"""
        return "Compliance: 98% of logs match standard JSON schema. 2% represent legacy text logs."

    @staticmethod
    def export_logs_to_file(query: str, output_format: str = "csv") -> str:
        """Export filtered logs to a file"""
        return f"Exported logs matching '{query}' to export_123.{output_format}."

    @staticmethod
    def correlate_logs_by_trace_id(trace_id: str) -> str:
        """Find all logs related to a specific trace ID"""
        return f"Trace {trace_id}: 1. Request In, 2. Auth Success, 3. DB Query, 4. Response Out."

    @staticmethod
    def summarize_error_types() -> str:
        """Summarize different types of errors found"""
        return "Error Types: ValueError (40%), ConnectionError (30%), TimeoutError (30%)."

    @staticmethod
    def detect_sensitive_info_in_logs() -> str:
        """Scan logs for potential PII or secrets"""
        return "Scan Result: Potential API Key found in 'app.log' line 4402. (Mock Alert)"

    @staticmethod
    def check_missing_logs() -> str:
        """Detect gaps or missing logs"""
        return "Gaps: No logs received from 'payment-service' for 5 minutes."

    @staticmethod
    def compare_log_periods(period1: str, period2: str) -> str:
        """Compare log stats between two periods"""
        return f"Comparison: Errors increased by 15% in {period2} vs {period1}."

    @staticmethod
    def get_log_agent_health() -> str:
        """Check health of the logging agent (e.g. Fluentd)"""
        return "Log Agent Status: Fluentd Running. Buffer usage: 10%."

    @staticmethod
    def cluster_log_messages() -> str:
        """Cluster similar log messages"""
        return "Clusters: Cluster A (Login Success) - 50k events. Cluster B (Failed Login) - 100 events."

    def get_all_tools(self) -> List[Tool]:
        return [
            Tool(name="search_logs", func=self.search_logs, description="Search for keyword in logs"),
            Tool(name="count_error_rate", func=self.count_error_rate, description="Count error rate"),
            Tool(name="extract_log_patterns", func=self.extract_log_patterns, description="Extract log patterns"),
            Tool(name="analyze_anomalies_in_logs", func=self.analyze_anomalies_in_logs, description="Analyze anomalies in logs"),
            Tool(name="filter_logs_by_level", func=self.filter_logs_by_level, description="Filter logs by level"),
            Tool(name="tail_logs", func=self.tail_logs, description="Tail log files"),
            Tool(name="get_log_volume_stats", func=self.get_log_volume_stats, description="Get log volume stats"),
            Tool(name="archive_old_logs", func=self.archive_old_logs, description="Archive old logs"),
            Tool(name="parse_json_logs", func=self.parse_json_logs, description="Parse JSON logs"),
            Tool(name="analyze_request_latency_from_logs", func=self.analyze_request_latency_from_logs, description="Analyze latency from logs"),
            Tool(name="identify_top_api_callers", func=self.identify_top_api_callers, description="Identify top callers"),
            Tool(name="check_log_retention_policy", func=self.check_log_retention_policy, description="Check retention policy"),
            Tool(name="validate_log_format_compliance", func=self.validate_log_format_compliance, description="Validate log format"),
            Tool(name="export_logs_to_file", func=self.export_logs_to_file, description="Export logs"),
            Tool(name="correlate_logs_by_trace_id", func=self.correlate_logs_by_trace_id, description="Correlate logs by Trace ID"),
            Tool(name="summarize_error_types", func=self.summarize_error_types, description="Summarize error types"),
            Tool(name="detect_sensitive_info_in_logs", func=self.detect_sensitive_info_in_logs, description="Detect sensitive info"),
            Tool(name="check_missing_logs", func=self.check_missing_logs, description="Check for missing logs"),
            Tool(name="compare_log_periods", func=self.compare_log_periods, description="Compare log periods"),
            Tool(name="get_log_agent_health", func=self.get_log_agent_health, description="Get log agent health"),
            Tool(name="cluster_log_messages", func=self.cluster_log_messages, description="Cluster log messages")
        ]
