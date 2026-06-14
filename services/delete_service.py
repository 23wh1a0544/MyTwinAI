import sqlite3

DB_PATH = "data/timetable.db"


def delete_class(class_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM classes WHERE id = ?",
        (class_id,)
    )

    conn.commit()
    conn.close()


def delete_assignment(assignment_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM assignments WHERE id = ?",
        (assignment_id,)
    )

    conn.commit()
    conn.close()


def delete_exam(exam_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM exams WHERE id = ?",
        (exam_id,)
    )

    conn.commit()
    conn.close()