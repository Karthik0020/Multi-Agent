from langchain.tools import Tool
from typing import List, Dict, Any
import datetime
import uuid
import json

class IncidentTools:
    """Comprehensive toolset for Incident Response Agent"""

    @staticmethod
    def create_incident_ticket(title: str, description: str, severity: str = "Medium") -> str:
        """Create a new incident ticket"""
        ticket_id = f"INC-{uuid.uuid4().hex[:8].upper()}"
        return f"Ticket Created: {ticket_id} | Title: {title} | Severity: {severity}"

    @staticmethod
    def update_ticket_status(ticket_id: str, status: str) -> str:
        """Update the status of a ticket"""
        return f"Ticket {ticket_id} status updated to: {status}"

    @staticmethod
    def get_ticket_details(ticket_id: str) -> str:
        """Get details of a specific ticket"""
        # Mocking data
        return json.dumps({
            "id": ticket_id,
            "title": "Service Latency Spike",
            "status": "Open",
            "severity": "High",
            "created_at": str(datetime.datetime.now())
        })

    @staticmethod
    def assign_ticket(ticket_id: str, assignee: str) -> str:
        """Assign ticket to a user or group"""
        return f"Ticket {ticket_id} assigned to {assignee}"

    @staticmethod
    def trigger_pagerduty_alert(message: str) -> str:
        """Trigger a PagerDuty alert (Mock)"""
        return f"PagerDuty Alert Triggered: {message}"

    @staticmethod
    def send_slack_notification(channel: str, message: str) -> str:
        """Send a notification to Slack channel"""
        return f"Slack message sent to #{channel}: {message}"

    @staticmethod
    def send_email_alert(to: str, subject: str, body: str) -> str:
        """Send an email alert"""
        return f"Email sent to {to} | Subject: {subject}"

    @staticmethod
    def lookup_runbook(service_name: str) -> str:
        """Find the runbook for a specific service"""
        runbooks = {
            "database": "DB_RECOVERY_PROCEDURE.md",
            "frontend": "FRONTEND_ROLLBACK.md",
            "payment": "PAYMENT_GATEWAY_TROUBLESHOOTING.md"
        }
        return f"Runbook for {service_name}: {runbooks.get(service_name.lower(), 'General_Incident_Response.md')}"

    @staticmethod
    def check_on_call_schedule() -> str:
        """Check who is currently on call"""
        return "Current On-Call: John Doe (Primary), Jane Smith (Secondary)"

    @staticmethod
    def escalate_incident(ticket_id: str, level: str = "2") -> str:
        """Escalate an incident to the next level"""
        return f"Incident {ticket_id} escalated to Level {level}"

    @staticmethod
    def get_incident_history(service_name: str) -> str:
        """Get history of incidents for a service"""
        return f"History for {service_name}: 3 incidents in last 30 days. Avg TTR: 45mins."

    @staticmethod
    def generate_incident_report(ticket_id: str) -> str:
        """Generate a post-mortem report draft"""
        return f"Generated Report Draft for {ticket_id}. Link: http://internal-docs/reports/{ticket_id}"

    @staticmethod
    def acknowledge_alert(alert_id: str) -> str:
        """Acknowledge an alert to stop pagination"""
        return f"Alert {alert_id} acknowledged."

    @staticmethod
    def resolve_alert(alert_id: str) -> str:
        """Mark an alert as resolved"""
        return f"Alert {alert_id} resolved."

    @staticmethod
    def start_war_room(topic: str) -> str:
        """Start a war room (e.g., Slack channel or Zoom)"""
        return f"War Room started: #war-room-{uuid.uuid4().hex[:6]}"

    @staticmethod
    def check_service_dependencies(service_name: str) -> str:
        """Check dependencies for a service"""
        return f"Dependencies for {service_name}: Redis (Healthy), Postgres (Degraded), Auth-Service (Healthy)"

    @staticmethod
    def broadcast_downtime_notice(service_name: str) -> str:
        """Broadcast downtime notice to users"""
        return f"Downtime notice broadcasted for {service_name}."

    @staticmethod
    def rollback_last_deployment(service_name: str) -> str:
        """Trigger a rollback for the service"""
        return f"Rollback initiated for {service_name}. Reverting to previous stable version."

    @staticmethod
    def restart_service(service_name: str) -> str:
        """Restart a specific service"""
        return f"Service {service_name} restart triggered."

    @staticmethod
    def clear_service_cache(service_name: str) -> str:
        """Clear cache for a specific service"""
        return f"Cache cleared for {service_name}."

    @staticmethod
    def get_active_incidents() -> str:
        """List all currently active incidents"""
        return "Active Incidents: [INC-1234 (High), INC-5678 (Low)]"

    def get_all_tools(self) -> List[Tool]:
        return [
            Tool(name="create_incident_ticket", func=self.create_incident_ticket, description="Create a new incident ticket"),
            Tool(name="update_ticket_status", func=self.update_ticket_status, description="Update the status of a ticket"),
            Tool(name="get_ticket_details", func=self.get_ticket_details, description="Get details of a ticket"),
            Tool(name="assign_ticket", func=self.assign_ticket, description="Assign ticket to a user"),
            Tool(name="trigger_pagerduty_alert", func=self.trigger_pagerduty_alert, description="Trigger a PagerDuty alert"),
            Tool(name="send_slack_notification", func=self.send_slack_notification, description="Send Slack notification"),
            Tool(name="send_email_alert", func=self.send_email_alert, description="Send email alert"),
            Tool(name="lookup_runbook", func=self.lookup_runbook, description="Find runbook for a service"),
            Tool(name="check_on_call_schedule", func=self.check_on_call_schedule, description="Check who is on call"),
            Tool(name="escalate_incident", func=self.escalate_incident, description="Escalate incident level"),
            Tool(name="get_incident_history", func=self.get_incident_history, description="Get incident history for service"),
            Tool(name="generate_incident_report", func=self.generate_incident_report, description="Generate incident report"),
            Tool(name="acknowledge_alert", func=self.acknowledge_alert, description="Acknowledge an alert"),
            Tool(name="resolve_alert", func=self.resolve_alert, description="Resolve an alert"),
            Tool(name="start_war_room", func=self.start_war_room, description="Start a war room channel"),
            Tool(name="check_service_dependencies", func=self.check_service_dependencies, description="Check service dependencies"),
            Tool(name="broadcast_downtime_notice", func=self.broadcast_downtime_notice, description="Broadcast downtime notice"),
            Tool(name="rollback_last_deployment", func=self.rollback_last_deployment, description="Rollback service deployment"),
            Tool(name="restart_service", func=self.restart_service, description="Restart a service"),
            Tool(name="clear_service_cache", func=self.clear_service_cache, description="Clear service cache"),
            Tool(name="get_active_incidents", func=self.get_active_incidents, description="List active incidents")
        ]
