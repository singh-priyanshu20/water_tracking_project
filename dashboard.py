import streamlit as st 
import pandas as pd 
from datetime import datetime 
from src.agent import WaterIntakeAgent
from src.database import log_intake, get_intake_history

if "tracker_started" not in st.session_state:
    st.session_state.tracker_started = False 


# Welcome Section 

if not st.session_state.tracker_started:
    st.title("💧 Water Intake Tracker")
    st.markdown("""
    Welcome to the Water Intake Tracker!
    Track your daily hydration with the help of AI assistant.
    """)
    if st.button("Start Tracking"):
        st.session_state.tracker_started = True
        st.experimental_rerun()

else:
    st.title("💧 Water Intake Dashboard")
    st.sidebar.header("Log Your Water Intake")

    user_id = st.sidebar.text_input("Enter your User ID:", value="user_01")
    
    intake_ml = st.sidebar.number_input("Water Intake (ml):", min_value=0, step=100)

    if st.sidebar.button("Submit"):
        if user_id and intake_ml:
            log_intake(user_id, intake_ml)
            st.success(f"Logged {intake_ml} ml of water for user {user_id}.")
            
            agent = WaterIntakeAgent()
            analysis = agent.analyze_intake(intake_ml)    
            st.info(f"AI Feedback: {analysis}")
    
    st.markdown("---")
    
    st.header("Water Intake History")

    if user_id:
        history = get_intake_history(user_id)
        if history:
            dates = [datetime.strptime(row[1], "%Y-%m-%d") for row in history]
            values = [row[0] for row in history]

            df = pd.DataFrame({
                "Date": dates,
                "Water Intake (ml)": values
            })

            st.dataframe(df)
            st.line_chart(df, x="Date", y="Water Intake (ml)")
        else:
            st.warning("No Water Intake data found. Please log your intake first.")
            