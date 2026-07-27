"""
pages/manual_entry.py
------------------------
Allows the user to manually type in a single patient's details via a
Streamlit form, then runs the Digital Twin ML pipeline and stores the
result in st.session_state for the Dashboard page.
"""

import streamlit as st
from utils.digital_twin import create_digital_twin


def render_manual_entry():
    """Renders the Manual Entry page."""
    try:
        st.title("✍️ Manual Patient Data Entry")
        st.info("Fill in the patient's details below to generate their AI Digital Twin.")

        with st.form("manual_entry_form"):
            col1, col2 = st.columns(2)

            with col1:
                patient_name = st.text_input("Patient Name", value="John Doe")
                age = st.number_input("Age", min_value=0, max_value=120, value=40)
                gender = st.selectbox("Gender", ["Male", "Female"])
                peg_allergy = st.selectbox("PEG Allergy History", ["No", "Yes"])

            with col2:
                alt = st.number_input("ALT (U/L)", min_value=0.0, max_value=500.0, value=30.0)
                ast = st.number_input("AST (U/L)", min_value=0.0, max_value=500.0, value=28.0)
                creatinine = st.number_input("Creatinine (mg/dL)", min_value=0.0, max_value=10.0, value=1.0, step=0.01)
                crp = st.number_input("CRP (mg/L)", min_value=0.0, max_value=200.0, value=8.0)

            col3, col4 = st.columns(2)
            with col3:
                immune_score = st.slider("Immune Score", 0, 100, 50)
            with col4:
                genetic_risk = st.slider("Genetic Risk Score", 0, 100, 30)

            submitted = st.form_submit_button("🧬 Generate Digital Twin", type="primary")

        if submitted:
            try:
                patient = {
                    "PatientName": patient_name,
                    "Age": age,
                    "Gender": gender,
                    "ALT": alt,
                    "AST": ast,
                    "Creatinine": creatinine,
                    "CRP": crp,
                    "PEG_Allergy": 1 if peg_allergy == "Yes" else 0,
                    "ImmuneScore": immune_score,
                    "GeneticRisk": genetic_risk,
                }

                with st.spinner("Running ML prediction and building Digital Twin..."):
                    twin = create_digital_twin(patient)

                st.session_state["current_patient"] = patient
                st.session_state["current_twin"] = twin

                st.success("Digital Twin generated successfully!")
                st.info("👉 Go to the **Dashboard** page to view the full results and charts.")

            except Exception as e:
                st.error(f"Error generating Digital Twin: {e}")

    except Exception as e:
        st.error(f"Error rendering Manual Entry page: {e}")
