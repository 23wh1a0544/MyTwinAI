import sqlite3
from services.notification_service import send_reminder_emails


def get_all_users():

    conn = sqlite3.connect("data/timetable.db")
    cursor = conn.cursor()

    cursor.execute("SELECT id, email FROM users")
    users = cursor.fetchall()

    conn.close()

    return users


if __name__ == "__main__":

    users = get_all_users()

    for user_id, email in users:
        print(f"Processing {email}")

        result = send_reminder_emails(user_id, email)

        print(result)