import streamlit as st
import time
from simulator import generate_data
from logic import get_recommendation, get_calorie_feedback
from storage import update_history, create_dataframe

st.set_page_config(page_title="Smart Gym System", layout="centered")

st.title("🏋️ Smart Gym Tracking System")

# Session state
if "history" not in st.session_state:
    st.session_state.history = []

# Sidebar (makes it look pro)
st.sidebar.header("Controls")
duration = st.sidebar.slider("Simulation Duration (seconds)", 10, 100, 30)

start = st.button("Start Workout Simulation")

if start:
    placeholder = st.empty()

    for _ in range(duration):
        data = generate_data()
        st.session_state.history = update_history(st.session_state.history, data)

        df = create_dataframe(st.session_state.history)

        with placeholder.container():
            col1, col2 = st.columns(2)

            with col1:
                st.metric("❤️ Heart Rate", data["heart_rate"])
                st.metric("🔥 Calories", data["calories"])

            with col2:
                st.metric("👣 Steps", data["steps"])
                st.write("🏃 Exercise:", data["exercise"])

            st.write("🤖 Recommendation:", get_recommendation(data["heart_rate"]))
            st.write("📊 Feedback:", get_calorie_feedback(data["calories"]))

            st.progress(data["heart_rate"] / 160)

            st.subheader("📈 Heart Rate Trend")
            st.line_chart(df)

        time.sleep(1)