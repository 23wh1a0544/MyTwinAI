import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime, time, date


def show_free_time_finder():

    st.title("🕒 Free Time Finder")

    if "user_id" not in st.session_state:
        st.warning("Please login first")
        st.stop()

    user_id = st.session_state.user_id

    selected_date = st.date_input(
        "Select Date",
        min_value=date.today()
    )

    selected_day = selected_date.strftime("%A")

    if st.button("Find Free Slots"):

        conn = sqlite3.connect("data/timetable.db")

        classes_df = pd.read_sql_query(
            """
            SELECT start_time, end_time
            FROM classes
            WHERE user_id = ?
            AND day = ?
            ORDER BY start_time
            """,
            conn,
            params=(
                user_id,
                selected_day
            )
        )

        exams_df = pd.read_sql_query(
            """
            SELECT exam_time, end_time
            FROM exams
            WHERE user_id = ?
            AND exam_date = ?
            ORDER BY exam_time
            """,
            conn,
            params=(
                user_id,
                str(selected_date)
            )
        )

        conn.close()

        busy_slots = []

        for _, row in classes_df.iterrows():

            start = datetime.strptime(
                row["start_time"],
                "%H:%M:%S"
            ).time()

            end = datetime.strptime(
                row["end_time"],
                "%H:%M:%S"
            ).time()

            busy_slots.append((start, end))

        for _, row in exams_df.iterrows():

            start = datetime.strptime(
                row["exam_time"],
                "%H:%M:%S"
            ).time()

            end = datetime.strptime(
                row["end_time"],
                "%H:%M:%S"
            ).time()

            busy_slots.append((start, end))

        busy_slots.sort(
            key=lambda x: x[0]
        )

        day_start = time(9, 0)
        day_end = time(23, 0)

        if selected_date == date.today():

            current_time = datetime.now().time()

            current_time = current_time.replace(
                second=0,
                microsecond=0
            )

            if current_time > day_start:
                day_start = current_time

        if len(busy_slots) == 0:
            st.success(
                f"No classes or exams on {selected_date}. Entire remaining day is free."
            )
            return

        st.subheader(
            f"Available Free Slots on {selected_date}"
        )

        previous_end = day_start
        free_slots_found = False

        for start, end in busy_slots:

            if end <= previous_end:
                continue

            if start > previous_end:

                st.write(
                    f"🕒 {previous_end.strftime('%H:%M')} "
                    f"to "
                    f"{start.strftime('%H:%M')}"
                )

                free_slots_found = True

            if end > previous_end:
                previous_end = end

        if previous_end < day_end:

            st.write(
                f"🕒 {previous_end.strftime('%H:%M')} "
                f"to "
                f"{day_end.strftime('%H:%M')}"
            )

            free_slots_found = True

        if not free_slots_found:
            st.info(
                "No free slots found."
            )