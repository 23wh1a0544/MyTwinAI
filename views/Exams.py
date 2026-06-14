import streamlit as st
import sqlite3
from datetime import date, datetime
from services.calendar_service import get_calendar_service
from services.calendar_events import add_event
from services.delete_service import delete_exam


def show_exams():

    st.title("Exam Manager")

    if "user_id" not in st.session_state:
        st.warning("Please login first")
        st.stop()

    user_id = st.session_state.user_id

    subject = st.text_input("Subject", key="exam_subject")

    exam_date = st.date_input(
        "Exam Date",
        min_value=date.today(),
        key="exam_date"
    )

    exam_time = st.time_input("Exam Time", key="exam_time")

    if st.button("Add Exam", key="add_exam"):

        conn = sqlite3.connect("data/timetable.db")
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO exams(
            user_id,
            subject,
            exam_date,
            exam_time
        )
        VALUES(?,?,?,?)
        """, (
            user_id,
            subject,
            str(exam_date),
            str(exam_time)
        ))

        conn.commit()
        conn.close()

        try:
            service = get_calendar_service(user_id)

            start_dt = datetime.combine(exam_date, exam_time)
            end_dt = start_dt  # same time exam event

            add_event(
                service,
                f"{subject} Exam",
                start_dt,
                end_dt
            )

        except Exception as e:
            st.warning(f"Calendar sync failed: {e}")

        st.success("Exam Added Successfully")
        st.rerun()

    st.subheader("Upcoming Exams")

    conn = sqlite3.connect("data/timetable.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, subject, exam_date, exam_time
        FROM exams
        WHERE user_id = ?
    """, (user_id,))

    rows = cursor.fetchall()
    conn.close()

    for row in rows:

        col1, col2 = st.columns([4, 1])

        with col1:
            st.write(f"{row[1]} | {row[2]} | {row[3]}")

        with col2:
            if st.button("Delete", key=f"exam_{row[0]}"):
                delete_exam(row[0])
                st.rerun()
