import streamlit as st
import sqlite3
import pandas as pd
from services.reminder_service import get_upcoming_reminders


def show_dashboard():

    st.title("My Twin AI Dashboard")

    if "user_id" not in st.session_state:
        st.warning("Please login first")
        st.stop()

    user_id = st.session_state.user_id

    conn = sqlite3.connect("data/timetable.db")

    classes = pd.read_sql_query(
        "SELECT * FROM classes WHERE user_id = ?",
        conn,
        params=(user_id,)
    )

    assignments = pd.read_sql_query(
        "SELECT * FROM assignments WHERE user_id = ?",
        conn,
        params=(user_id,)
    )

    exams = pd.read_sql_query(
        "SELECT * FROM exams WHERE user_id = ?",
        conn,
        params=(user_id,)
    )

    conn.close()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Classes", len(classes))

    with col2:
        pending = len(assignments[assignments["status"] != "Completed"])
        st.metric("Pending Assignments", pending)

    with col3:
        st.metric("Upcoming Exams", len(exams))

    st.divider()

    st.subheader("Recent Classes")
    st.dataframe(classes)

    st.subheader("Assignments")
    st.dataframe(assignments)

    st.subheader("Exams")
    st.dataframe(exams)

    st.subheader("Upcoming Reminders")

    reminders = get_upcoming_reminders(user_id)

    if reminders:
        for reminder in reminders:
            st.warning(reminder)
    else:
        st.success("No upcoming reminders.")
