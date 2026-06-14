from services.reminder_service import get_upcoming_reminders
from services.email_service import send_email


def send_reminder_emails(user_id, email):

    reminders = get_upcoming_reminders(user_id)

    if not reminders:
        return "No Upcoming Reminders"

    message = "\n".join(reminders)

    success = send_email(
        email,
        "My Twin AI Reminder",
        message
    )

    return "Reminder Email Sent" if success else "Email Failed"
