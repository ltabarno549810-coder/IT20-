import streamlit as st

from models.db import init_db
from models.prediction_model import bootstrap_model
from views.predict_view import show_predict_view
from views.history_view import show_history_view
from views.dashboard_view import show_dashboard_view

def main():
    st.set_page_config(page_title="Food Delivery Delay Prediction System", page_icon="🍔", layout="wide")

    init_db()
    bootstrap_model()

    st.sidebar.title("Navigation")
    page = st.sidebar.radio("Go to", ["Dashboard", "Predict Delivery", "Prediction History"])

    if page == "Dashboard":
        show_dashboard_view()
    elif page == "Predict Delivery":
        show_predict_view()
    else:
        show_history_view()

if __name__ == "__main__":
    main()
