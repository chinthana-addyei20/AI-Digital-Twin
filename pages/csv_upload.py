"""
pages/csv_upload.py
----------------------
Lets the user upload a CSV file of patient records, runs the Digital
Twin ML pipeline (allergy + side-effect risk prediction) on every row,
and stores the results in st.session_state so the Dashboard page can
display them.

Expected CSV columns (case-sensitive):
    PatientName, Age, Gender, ALT, AST, Creatinine, CRP,
    PEG_Allergy, ImmuneScore, GeneticRisk
(Missing optional columns are defaulted sensibly.)
"""

import streamlit as st
import pandas as pd
from utils.digital_twin import create_digital_twin


REQUIRED_COLUMNS = ["Age", "Gender", "ALT", "AST", "Creatinine", "CRP"]


def render_csv_upload():
    """Renders the CSV Upload page."""
    try:
        st.title("📁 Upload Patient CSV")
        st.info(
            "Upload a CSV file containing one or more patient records. "
            "Required columns: " + ", ".join(REQUIRED_COLUMNS) +
            ". Optional columns: PatientName, PEG_Allergy, ImmuneScore, GeneticRisk."
        )

        uploaded_file = st.file_uploader("Choose a CSV file", type=["csv"])

        if uploaded_file is not None:
            try:
                df = pd.read_csv(uploaded_file)
                st.success(f"File loaded successfully with {len(df)} rows.")
                st.dataframe(df.head(20), use_container_width=True)

                missing_cols = [c for c in REQUIRED_COLUMNS if c not in df.columns]
                if missing_cols:
                    st.error(f"Missing required columns: {missing_cols}")
                    return

                if st.button("🚀 Run Digital Twin Analysis on All Rows", type="primary"):
                    with st.spinner("Running ML predictions for all patients..."):
                        twins = []
                        errors = 0
                        for idx, row in df.iterrows():
                            try:
                                patient = row.to_dict()
                                patient.setdefault("PatientName", f"Patient_{idx + 1}")
                                twin = create_digital_twin(patient)
                                twins.append(twin)
                            except Exception:
                                errors += 1
                                continue

                        st.session_state["batch_twins"] = twins
                        # Also set the first patient as the "current" one for quick viewing
                        if twins:
                            st.session_state["current_twin"] = twins[0]
                            st.session_state["current_patient"] = twins[0]["patient_details"]

                    st.success(
                        f"Analysis complete: {len(twins)} patients processed successfully"
                        + (f", {errors} rows failed." if errors else ".")
                    )
                    st.info("👉 Go to the **Dashboard** page to view results and charts.")

            except Exception as e:
                st.error(f"Error reading/processing CSV file: {e}")
        else:
            st.markdown("##### Sample CSV format")
            sample_df = pd.DataFrame([{
                "PatientName": "Rahul Verma", "Age": 45, "Gender": "Male",
                "ALT": 47, "AST": 42, "Creatinine": 1.06, "CRP": 19.5,
                "PEG_Allergy": 1, "ImmuneScore": 55, "GeneticRisk": 65,
            }])
            st.dataframe(sample_df, use_container_width=True)

    except Exception as e:
        st.error(f"Error rendering CSV Upload page: {e}")