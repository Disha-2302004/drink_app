import streamlit as st
from pages import login_page, notebook_page, feedback_page

# -------------------------
# Sidebar Navigation
# -------------------------
st.set_page_config(page_title="Drink Recommender", page_icon="🥤", layout="wide")

PAGES = {
    "🔐 Login": login_page.show,
    "📒 Notebook": notebook_page.show,
    "📝 Feedback": feedback_page.show
}

choice = st.sidebar.radio("Navigation", list(PAGES.keys()))

if choice == "🔐 Login":
    PAGES[choice]()
elif st.session_state.get("logged_in", False):
    PAGES[choice]()
else:
    st.warning("⚠️ Please login first.")
