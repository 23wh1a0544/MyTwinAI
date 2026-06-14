import streamlit as st
import sqlite3
from datetime import date
from services.delete_service import delete_assignment


def show_assignments():

    st.title("Assignment Tracker")

    if "user_id" not in st.session_state:
        st.warning("Please login first")
        st.stop()

    user_id = st.session_state.user_id

    title = st.text_input("Assignment Title", key="assignment_title")
    subject = st.text_input("Subject", key="assignment_subject")

    deadline = st.date_input(
        "Deadline",
        min_value=date.today(),
        key="assignment_deadline"
    )

    priority = st.selectbox(
        "Priority",
        ["Low", "Medium", "High"],
        key="assignment_priority"
    )

    status = st.selectbox(
        "Status",
        ["Pending", "In Progress", "Completed"],
        key="assignment_status"
    )

    if st.button("Add Assignment", key="add_assignment"):

        if not title or not subject:
            st.error("Please fill all fields")
            return

        conn = sqlite3.connect("data/timetable.db")
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO assignments(
            user_id,
            title,
            subject,
            deadline,
            priority,
            status
        )
        VALUES(?,?,?,?,?,?)
        """, (
            user_id,
            title,
            subject,
            str(deadline),
            priority,
            status
        ))

        conn.commit()
        conn.close()

        st.success("Assignment Added Successfully")
        st.rerun()

    st.subheader("All Assignments")

    conn = sqlite3.connect("data/timetable.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, title, subject, deadline, priority, status
        FROM assignments
        WHERE user_id = ?
    """, (user_id,))

    rows = cursor.fetchall()
    conn.close()

    for row in rows:

        col1, col2 = st.columns([4, 1])

        with col1:
            st.write(f"{row[1]} | {row[2]} | {row[3]} | {row[4]} | {row[5]}")

        with col2:
            if st.button("Delete", key=f"assign_{row[0]}"):
                delete_assignment(row[0])
                st.rerun()
