import sqlite3


def get_project_data(user_id):

    conn = sqlite3.connect("data/timetable.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM classes WHERE user_id = ?", (user_id,))
    classes = cursor.fetchall()

    cursor.execute("SELECT * FROM assignments WHERE user_id = ?", (user_id,))
    assignments = cursor.fetchall()

    cursor.execute("SELECT * FROM exams WHERE user_id = ?", (user_id,))
    exams = cursor.fetchall()

    conn.close()

    return {
        "classes": classes,
        "assignments": assignments,
        "exams": exams
    }