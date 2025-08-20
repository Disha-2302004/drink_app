import streamlit as st
import json
from pathlib import Path

FEEDBACK_FILE = Path("data/feedback.json")

def show():
    st.title("📝 Feedback Page")

    fb = st.text_area("Share your feedback")
    rating = st.slider("Rate us", 1, 5, 3)

    if st.button("Submit Feedback"):
        feedback_entry = {"feedback": fb, "rating": rating}
        feedback_list = []

        if FEEDBACK_FILE.exists():
            with open(FEEDBACK_FILE, "r") as f:
                feedback_list = json.load(f)

        feedback_list.append(feedback_entry)

        with open(FEEDBACK_FILE, "w") as f:
            json.dump(feedback_list, f, indent=4)

        st.success("✅ Thank you for your feedback!")
