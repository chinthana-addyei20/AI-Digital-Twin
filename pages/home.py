"""
pages/home.py
---------------
Landing / Home page for the AI Digital Twin Streamlit application.
Gives an overview of the project, tech stack, and workflow, plus the
mandatory educational-use disclaimer.
"""

import streamlit as st


def render_home():
    """Renders the Home page content."""
    try:
        st.title("🧬 AI Digital Twin for Personalized mRNA Vaccine Simulation")
        st.subheader("Using Machine Learning and Medical Report Analysis")

        st.markdown("---")

        st.warning(
            "⚠️ **Educational & Academic Use Only** — This application uses a "
            "100% synthetic dataset and demonstration ML models. It does **not** "
            "provide real medical advice, diagnosis, or clinical predictions. "
            "Always consult a licensed healthcare professional for real medical decisions."
        )

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric(label="Synthetic Patient Records", value="5,000")
        with col2:
            st.metric(label="ML Models", value="2 (RandomForest)")
        with col3:
            st.metric(label="Risk Categories", value="Low / Medium / High")

        st.markdown("---")
        st.markdown("### 🔍 What this app does")
        st.markdown(
            """
            This project simulates an **AI-powered Digital Twin** of a patient to
            explore, for learning purposes, how machine learning *could* be applied
            to personalize mRNA vaccine risk screening. It combines:

            - 📄 **OCR-based medical report analysis** (OpenCV + pytesseract + regex)
            - 🧮 **Machine learning risk prediction** (Scikit-Learn RandomForest)
            - 🧍 **A virtual "Digital Twin" patient profile** with a rule-based recommendation
            - 📊 **Interactive Plotly dashboards** for visualizing risk
            """
        )

        st.markdown("### 🗂️ How to use this app")
        st.markdown(
            """
            1. Go to **CSV Upload** to analyze a batch of patients from a CSV file, **or**
            2. Go to **Manual Entry** to type in a single patient's details, **or**
            3. Go to **Medical Report Upload** to upload a photo/scan of a lab report
               and let OCR extract the values automatically.
            4. Then visit the **Dashboard** to view the generated Digital Twin,
               risk predictions, and charts.
            """
        )

        st.markdown("---")
        st.markdown("### 🧰 Tech Stack")
        st.markdown(
            "`Python 3.12` • `Streamlit` • `Scikit-Learn` • `Pandas` • `NumPy` • "
            "`OpenCV` • `pytesseract` • `Pillow` • `Joblib` • `Plotly`"
        )

    except Exception as e:
        st.error(f"Error rendering Home page: {e}")
