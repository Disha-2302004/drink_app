import streamlit as st
import json
from pathlib import Path
from utils.auth import check_credentials

USERS_FILE = Path("data/users.json")

def show():
    st.title("🔐 Login Page")

    if "logged_in" not in st.session_state:
        st.session_state["logged_in"] = False

    if not st.session_state["logged_in"]:
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        if st.button("Login"):
            if check_credentials(username, password, USERS_FILE):
                st.session_state["logged_in"] = True
                st.success("✅ Logged in successfully!")
            else:
                st.error("❌ Invalid username or password")
    else:
        st.success("You are already logged in.")
