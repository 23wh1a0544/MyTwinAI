import streamlit as st
import sqlite3


DB_PATH = "data/timetable.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def show_authentication():

    st.title("My Twin AI")

    tab1, tab2 = st.tabs(["Login", "Signup"])

    with tab1:

        st.subheader("Login")

        login_email = st.text_input("Email", key="login_email").strip()
        login_password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button("Login", key="login_btn"):

            if login_email == "" or login_password == "":
                st.warning("Please enter email and password")
                return

            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute("""
                SELECT id, name, email
                FROM users
                WHERE email = ?
                AND password = ?
            """, (login_email, login_password))

            user = cursor.fetchone()
            conn.close()

            if user:

                st.session_state.clear()

                st.session_state.logged_in = True
                st.session_state.user_id = user[0]
                st.session_state.user_name = user[1]
                st.session_state.user_email = user[2]

                st.success(f"Welcome {user[1]}!")

                st.rerun()

            else:
                st.error("Invalid Email or Password")

    with tab2:

        st.subheader("Create Account")

        name = st.text_input("Full Name", key="signup_name").strip()
        signup_email = st.text_input("Email", key="signup_email").strip()
        signup_password = st.text_input(
            "Password",
            type="password",
            key="signup_password"
        )
        confirm_password = st.text_input(
            "Confirm Password",
            type="password",
            key="confirm_password"
        )

        if st.button("Create Account", key="signup_btn"):

            if not name or not signup_email or not signup_password:
                st.warning("Please fill all fields.")
                return

            if signup_password != confirm_password:
                st.error("Passwords do not match!")
                return

            conn = get_connection()
            cursor = conn.cursor()

            try:
                cursor.execute("""
                    INSERT INTO users(name, email, password)
                    VALUES (?, ?, ?)
                """, (name, signup_email, signup_password))

                conn.commit()
                conn.close()

                st.success("Account Created Successfully!")

            except sqlite3.IntegrityError:
                conn.close()
                st.error("Email already exists!")
