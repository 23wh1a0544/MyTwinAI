from services.conflict_service import check_conflict
from services.delete_service import delete_class
import streamlit as st
import sqlite3
from services.calendar_service import get_calendar_service
from services.calendar_events import add_event
from datetime import date, datetime


def show_timetable():

    st.title("Classes Manager")

    if "user_id" not in st.session_state:
        st.warning("Please login first")
        st.stop()

    user_id = st.session_state.user_id

    subject = st.text_input("Subject")
    faculty = st.text_input("Faculty")

    day = st.selectbox(
        "Day",
        ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
    )

    start_time = st.time_input("Start Time")
    end_time = st.time_input("End Time")

    if st.button("Add Class"):

        subject = subject.strip()
        faculty = faculty.strip()

        if not subject or not faculty:
            st.error("Please enter both subject and faculty.")
            return

        if end_time <= start_time:
            st.error("End time must be later than start time.")
            return

        start_time_value = start_time.strftime("%H:%M:%S")
        end_time_value = end_time.strftime("%H:%M:%S")

        conn = sqlite3.connect("data/timetable.db")
        cursor = conn.cursor()

        cursor.execute("""
            SELECT start_time, end_time
            FROM classes
            WHERE day = ?
            AND user_id = ?
        """, (day, user_id))

        existing_classes = cursor.fetchall()

        for cls in existing_classes:
            if check_conflict(
                cls[0],
                cls[1],
                start_time_value,
                end_time_value
            ):
                st.error("Scheduling conflict detected.")
                conn.close()
                return

        cursor.execute("""
            INSERT INTO classes(
                user_id,
                subject,
                faculty,
                day,
                start_time,
                end_time
            )
            VALUES(?,?,?,?,?,?)
        """, (
            user_id,
            subject,
            faculty,
            day,
            start_time_value,
            end_time_value
        ))

        conn.commit()

        try:
            service = get_calendar_service(user_id)

            start_datetime = datetime.combine(date.today(), start_time)
            end_datetime = datetime.combine(date.today(), end_time)

            add_event(
                service,
                subject,
                start_datetime,
                end_datetime
            )

        except Exception as e:
            st.warning(f"Calendar sync failed: {e}")

        conn.close()

        st.success("Class added successfully.")

    st.divider()
    st.subheader("Your Classes")

    conn = sqlite3.connect("data/timetable.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, subject, day, start_time, end_time
        FROM classes
        WHERE user_id = ?
    """, (user_id,))

    classes = cursor.fetchall()
    conn.close()

    for cls in classes:

        col1, col2 = st.columns([4, 1])

        with col1:
            st.write(f"{cls[1]} | {cls[2]} | {cls[3]} - {cls[4]}")

        with col2:
            if st.button("Delete", key=f"class_{cls[0]}"):
                delete_class(cls[0])
                st.rerun()
