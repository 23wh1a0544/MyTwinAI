import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime, time


def show_free_time_finder():

    st.title("Free Time Finder")

    if "user_id" not in st.session_state:
        st.warning("Please login first")
        st.stop()

    user_id = st.session_state.user_id

    selected_day = st.selectbox(
        "Select Day",
        ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
    )

    if st.button("Find Free Slots"):

        conn = sqlite3.connect("data/timetable.db")

        query = """
        SELECT start_time, end_time
        FROM classes
        WHERE day = ?
        AND user_id = ?
        ORDER BY start_time
        """

        df = pd.read_sql_query(
            query,
            conn,
            params=(selected_day, user_id)
        )

        conn.close()

        if len(df) == 0:
            st.success(f"No classes on {selected_day}. Entire day is free.")
            return

        st.subheader("Available Free Slots")

        day_start = time(9, 0)
        day_end = time(17, 0)
        previous_end = day_start
        free_slots_found = False

        for _, row in df.iterrows():

            class_start = datetime.strptime(row["start_time"], "%H:%M:%S").time()
            class_end = datetime.strptime(row["end_time"], "%H:%M:%S").time()

            if previous_end < class_start:
                st.write(f"{previous_end.strftime('%H:%M')} to {class_start.strftime('%H:%M')}")
                free_slots_found = True

            if class_end > previous_end:
                previous_end = class_end

        if previous_end < day_end:
            st.write(f"{previous_end.strftime('%H:%M')} to {day_end.strftime('%H:%M')}")
            free_slots_found = True

        if not free_slots_found:
            st.info(f"No free slots found on {selected_day}.")
