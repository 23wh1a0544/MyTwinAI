from datetime import datetime, timedelta
import sqlite3

DB_PATH = "data/timetable.db"
DATE_FORMAT = "%Y-%m-%d"


def _parse_date(date_text):
    try:
        return datetime.strptime(date_text, DATE_FORMAT).date()
    except ValueError:
        return None


def get_upcoming_reminders(user_id):

    reminders = []

    today = datetime.today().date()
    two_days_later = today + timedelta(days=2)

    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()

            cursor.execute("""
                SELECT title, deadline
                FROM assignments
                WHERE user_id = ?
            """, (user_id,))
            assignments = cursor.fetchall()

            cursor.execute("""
                SELECT subject, exam_date
                FROM exams
                WHERE user_id = ?
            """, (user_id,))
            exams = cursor.fetchall()

    except sqlite3.Error:
        return reminders

    for title, deadline in assignments:
        due = _parse_date(deadline)
        if due and today <= due <= two_days_later:
            reminders.append(f"Assignment '{title}' due {due}")

    for subject, exam_date in exams:
        exam = _parse_date(exam_date)
        if exam and today <= exam <= two_days_later:
            reminders.append(f"Exam '{subject}' on {exam}")

    return reminders

