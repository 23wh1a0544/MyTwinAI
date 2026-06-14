import streamlit as st
from Authentication import show_authentication
from views.Dashboard import show_dashboard
from views.Timetable import show_timetable
from views.Assignments import show_assignments
from views.Exams import show_exams
from views.AI_Assistant import show_ai_assistant
from views.Free_Time_Finder import show_free_time_finder



st.set_page_config(
    page_title="My Twin AI",
    page_icon="M",
    layout="wide"
)

st.markdown(
    """
    <style>
    .stApp {
        background: #f7f9fc;
    }

    h1, h2, h3 {
        color: #1f2937;
        letter-spacing: 0;
    }

    section[data-testid="stSidebar"] {
        background: #ffffff;
        border-right: 1px solid #e5e7eb;
    }

    div[data-testid="stMetric"] {
        background: #ffffff;
        border: 1px solid #e5e7eb;
        border-radius: 8px;
        padding: 16px;
        box-shadow: 0 1px 2px rgba(15, 23, 42, 0.05);
    }

    .stButton > button {
        border-radius: 8px;
        border: 1px solid #2563eb;
        background: #2563eb;
        color: #ffffff;
        font-weight: 600;
    }

    .stButton > button:hover {
        border-color: #1d4ed8;
        background: #1d4ed8;
        color: #ffffff;
    }

    div[data-testid="stDataFrame"] {
        border: 1px solid #e5e7eb;
        border-radius: 8px;
        overflow: hidden;
    }

    div[data-testid="stDataFrame"] * {
        color: #111827 !important;
    }

    div[data-testid="stDataFrame"] [role="columnheader"],
    div[data-testid="stDataFrame"] [role="gridcell"] {
        color: #111827 !important;
    }

    div[data-testid="stDataFrame"] [role="columnheader"] {
        background: #eaf1fb !important;
        font-weight: 700 !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_name" not in st.session_state:
    st.session_state.user_name = ""

if "user_email" not in st.session_state:
    st.session_state.user_email = ""

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if not st.session_state.logged_in:
    show_authentication()

else:

    if "show_profile" not in st.session_state:
        st.session_state.show_profile = False

    if st.sidebar.button("Profile"):
        st.session_state.show_profile = not st.session_state.show_profile

    if st.session_state.show_profile:

        st.sidebar.write("Name:", st.session_state.user_name)
        st.sidebar.write("Email:", st.session_state.user_email)

        if st.sidebar.button("Logout"):
            st.session_state.logged_in = False
            st.session_state.user_name = ""
            st.session_state.user_email = ""
            st.session_state.user_id = None
            st.rerun()

        st.sidebar.markdown("---")

    page = st.sidebar.radio(
        "Navigation",
        [
            "Dashboard",
            "Timetable",
            "Assignments",
            "Exams",
            "AI Assistant",
            "Free Time Finder"
        ]
    )

    if page == "Dashboard":
        show_dashboard()

    elif page == "Timetable":
        show_timetable()

    elif page == "Assignments":
        show_assignments()

    elif page == "Exams":
        show_exams()

    elif page == "AI Assistant":
        show_ai_assistant()

    elif page == "Free Time Finder":
        show_free_time_finder()
