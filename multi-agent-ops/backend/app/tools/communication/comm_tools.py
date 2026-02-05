from langchain.tools import Tool
from typing import List, Dict, Any

class CommunicationTools:
    """Comprehensive toolset for Communication Coordinator Agent"""

    @staticmethod
    def send_slack_message(channel: str, text: str) -> str:
        """Send a message to a Slack channel"""
        return f"Slack sent to #{channel}: {text}"

    @staticmethod
    def send_email_notification(recipient: str, subject: str, body: str) -> str:
        """Send an email notification"""
        return f"Email sent to {recipient}. Subject: {subject}"

    @staticmethod
    def create_jira_ticket(project: str, summary: str, description: str) -> str:
        """Create a Jira ticket"""
        return f"Jira ticket created in {project}: {summary}. Key: PROJ-101"

    @staticmethod
    def update_status_page(status: str, message: str) -> str:
        """Update the public status page"""
        return f"Status Page Updated: {status} - {message}"

    @staticmethod
    def schedule_meeting(topic: str, participants: str) -> str:
        """Schedule a meeting with participants"""
        return f"Meeting scheduled: '{topic}' with {participants}."

    @staticmethod
    def broadcast_announcement(message: str) -> str:
        """Broadcast an announcement to all engineers"""
        return f"Broadcast sent: {message}"

    @staticmethod
    def get_user_contact_info(username: str) -> str:
        """Get contact info for a user"""
        return f"User {username}: email={username}@company.com, slack=@{username}"

    @staticmethod
    def send_sms_alert(phone_number: str, message: str) -> str:
        """Send an SMS alert"""
        return f"SMS sent to {phone_number}: {message}"

    @staticmethod
    def start_video_call(topic: str) -> str:
        """Start a video call (Zoom/Meet)"""
        return f"Video Call Started: https://zoom.us/j/123456789 (Topic: {topic})"

    @staticmethod
    def transcribe_meeting_recording(recording_url: str) -> str:
        """Transcribe a meeting recording (Mock)"""
        return "Transcription: 'Okay, let's fix the production bug...' (Mock)"

    @staticmethod
    def summarize_discussion_thread(thread_id: str) -> str:
        """Summarize a discussion thread"""
        return "Summary: The team decided to rollback the latest release due to latency issues."

    @staticmethod
    def translate_message(text: str, target_language: str) -> str:
        """Translate a message"""
        return f"Translated to {target_language}: [Translated Text Mock]"

    @staticmethod
    def manage_notification_preferences(user: str, preferences: str) -> str:
        """Update notification preferences for a user"""
        return f"Preferences updated for {user}: {preferences}"

    @staticmethod
    def check_communication_channels_health() -> str:
        """Check if Slack/Email/Jira are up"""
        return "Channels Status: Slack (UP), Email (UP), Jira (Slow)."

    @staticmethod
    def send_survey_to_team(question: str) -> str:
        """Send a quick survey to the team"""
        return f"Survey sent: '{question}'"

    @staticmethod
    def collect_feedback_results(survey_id: str) -> str:
        """Collect feedback results"""
        return "Feedback: 80% voted 'Yes', 20% voted 'No'."

    @staticmethod
    def publish_release_notes(version: str, notes: str) -> str:
        """Publish release notes"""
        return f"Release Notes published for {version}."

    @staticmethod
    def notify_stakeholders(group: str, message: str) -> str:
        """Notify specific stakeholder group"""
        return f"Stakeholders ({group}) notified: {message}"

    @staticmethod
    def archive_discussion_channel(channel: str) -> str:
        """Archive an old discussion channel"""
        return f"Channel #{channel} archived."

    @staticmethod
    def create_discussion_thread(topic: str) -> str:
        """Create a new discussion thread"""
        return f"Thread created: '{topic}'"

    def get_all_tools(self) -> List[Tool]:
        return [
            Tool(name="send_slack_message", func=self.send_slack_message, description="Send Slack message"),
            Tool(name="send_email_notification", func=self.send_email_notification, description="Send email"),
            Tool(name="create_jira_ticket", func=self.create_jira_ticket, description="Create Jira ticket"),
            Tool(name="update_status_page", func=self.update_status_page, description="Update status page"),
            Tool(name="schedule_meeting", func=self.schedule_meeting, description="Schedule meeting"),
            Tool(name="broadcast_announcement", func=self.broadcast_announcement, description="Broadcast announcement"),
            Tool(name="get_user_contact_info", func=self.get_user_contact_info, description="Get user contact"),
            Tool(name="send_sms_alert", func=self.send_sms_alert, description="Send SMS"),
            Tool(name="start_video_call", func=self.start_video_call, description="Start video call"),
            Tool(name="transcribe_meeting_recording", func=self.transcribe_meeting_recording, description="Transcribe meeting"),
            Tool(name="summarize_discussion_thread", func=self.summarize_discussion_thread, description="Summarize discussion"),
            Tool(name="translate_message", func=self.translate_message, description="Translate message"),
            Tool(name="manage_notification_preferences", func=self.manage_notification_preferences, description="Manage preferences"),
            Tool(name="check_communication_channels_health", func=self.check_communication_channels_health, description="Check comms health"),
            Tool(name="send_survey_to_team", func=self.send_survey_to_team, description="Send survey"),
            Tool(name="collect_feedback_results", func=self.collect_feedback_results, description="Collect feedback"),
            Tool(name="publish_release_notes", func=self.publish_release_notes, description="Publish release notes"),
            Tool(name="notify_stakeholders", func=self.notify_stakeholders, description="Notify stakeholders"),
            Tool(name="archive_discussion_channel", func=self.archive_discussion_channel, description="Archive channel"),
            Tool(name="create_discussion_thread", func=self.create_discussion_thread, description="Create discussion thread")
        ]
