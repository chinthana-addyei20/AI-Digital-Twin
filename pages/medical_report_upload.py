"""
pages/medical_report_upload.py
---------------------------------
Lets the user upload a photo/scan (JPG, JPEG, PNG) of a medical lab
report. Runs the OpenCV preprocessing pipeline, then pytesseract OCR,
then regex field extraction. Displays the extracted fields in an
EDITABLE form (OCR is never 100% reliable) so the user can correct
any mistakes before generating the Digital Twin.
"""

import streamlit as st
from PIL import Image

from utils.preprocessing import preprocess_pipeline, is_image_too_blurry, compute_blur_score
from utils.ocr import extract_text_from_image
from utils.regex_extractor import extract_fields_from_text
from utils.digital_twin import create_digital_twin


def _clamp(value, min_value, max_value, default):
    """
    Safely clamps an OCR-extracted numeric value into the allowed
    [min_value, max_value] range for a given form field.

    OCR can sometimes misread decimal points (e.g. "1.06" -> "106"),
    producing values wildly outside a field's plausible range. Rather
    than letting that crash the Streamlit form (number_input requires
    min_value <= value <= max_value), we clamp it and let the user
    visually notice/correct the value in the editable form.
    """
    try:
        if value is None:
            return default
        value = float(value)
        return max(min_value, min(value, max_value))
    except (TypeError, ValueError):
        return default


def render_medical_report_upload():
    """Renders the Medical Report Upload page."""
    try:
        st.title("🖼️ Upload Medical Report (Image)")
        st.info(
            "Upload a JPG/JPEG/PNG photo or scan of a lab report. The app will "
            "preprocess it with OpenCV, extract text with OCR, and parse key "
            "values automatically. Please review and correct the extracted "
            "values below before generating the Digital Twin — OCR can make mistakes."
        )

        uploaded_image = st.file_uploader(
            "Choose a medical report image", type=["jpg", "jpeg", "png"]
        )

        if uploaded_image is not None:
            try:
                pil_image = Image.open(uploaded_image)

                col1, col2 = st.columns(2)
                with col1:
                    st.markdown("##### Uploaded Image")
                    st.image(pil_image, use_column_width=True)

                # --- Blur check (OpenCV Laplacian-variance method) ---
                # Runs BEFORE the full preprocessing/OCR pipeline so we don't
                # waste time trying to OCR an image that's too blurry to read
                # reliably, and so the user gets clear, immediate feedback.
                blur_score = compute_blur_score(pil_image)
                if is_image_too_blurry(pil_image):
                    st.error(
                        f"❌ Image not recognized — it appears too blurry to read reliably "
                        f"(sharpness score: {blur_score:.1f}). Please upload a clearer photo or "
                        f"scan of the medical report: hold the camera steady, ensure good lighting, "
                        f"and make sure the text is in focus before capturing."
                    )
                    return

                with st.spinner("Preprocessing image with OpenCV..."):
                    processed_image = preprocess_pipeline(pil_image)

                with col2:
                    st.markdown("##### Preprocessed Image (for OCR)")
                    st.image(processed_image, use_column_width=True, clamp=True)

                with st.spinner("Extracting text via OCR (pytesseract)..."):
                    raw_text = extract_text_from_image(processed_image)

                with st.expander("📝 View Raw OCR Text"):
                    st.text(raw_text if raw_text else "No text detected.")

                extracted_fields = extract_fields_from_text(raw_text)

                st.markdown("---")
                st.markdown("### ✏️ Review & Edit Extracted Values")
                st.caption(
                    "OCR-extracted values are pre-filled below. Please verify and correct as needed. "
                    "Values outside plausible medical ranges (likely OCR misreads) are auto-capped — double-check them."
                )

                with st.form("ocr_review_form"):
                    col_a, col_b = st.columns(2)
                    with col_a:
                        patient_name = st.text_input(
                            "Patient Name", value=extracted_fields.get("PatientName") or ""
                        )
                        age = st.number_input(
                            "Age", min_value=0, max_value=120,
                            value=int(_clamp(extracted_fields.get("Age"), 0, 120, 40))
                        )
                        gender = st.selectbox(
                            "Gender", ["Male", "Female"],
                            index=0 if (extracted_fields.get("Gender") or "Male") == "Male" else 1
                        )
                        peg_allergy = st.selectbox("PEG Allergy History", ["No", "Yes"])

                    with col_b:
                        alt = st.number_input(
                            "ALT (U/L)", min_value=0.0, max_value=500.0,
                            value=_clamp(extracted_fields.get("ALT"), 0.0, 500.0, 30.0)
                        )
                        ast = st.number_input(
                            "AST (U/L)", min_value=0.0, max_value=500.0,
                            value=_clamp(extracted_fields.get("AST"), 0.0, 500.0, 28.0)
                        )
                        creatinine = st.number_input(
                            "Creatinine (mg/dL)", min_value=0.0, max_value=10.0, step=0.01,
                            value=_clamp(extracted_fields.get("Creatinine"), 0.0, 10.0, 1.0)
                        )
                        crp = st.number_input(
                            "CRP (mg/L)", min_value=0.0, max_value=200.0,
                            value=_clamp(extracted_fields.get("CRP"), 0.0, 200.0, 8.0)
                        )

                    col_c, col_d = st.columns(2)
                    with col_c:
                        immune_score = st.slider("Immune Score", 0, 100, 50)
                    with col_d:
                        genetic_risk = st.slider("Genetic Risk Score", 0, 100, 30)

                    confirmed = st.form_submit_button("🧬 Generate Digital Twin", type="primary")

                if confirmed:
                    patient = {
                        "PatientName": patient_name or "Unknown Patient",
                        "Age": age, "Gender": gender, "ALT": alt, "AST": ast,
                        "Creatinine": creatinine, "CRP": crp,
                        "PEG_Allergy": 1 if peg_allergy == "Yes" else 0,
                        "ImmuneScore": immune_score, "GeneticRisk": genetic_risk,
                    }
                    with st.spinner("Running ML prediction and building Digital Twin..."):
                        twin = create_digital_twin(patient)

                    st.session_state["current_patient"] = patient
                    st.session_state["current_twin"] = twin

                    st.success("Digital Twin generated successfully!")
                    st.info("👉 Go to the **Dashboard** page to view the full results and charts.")

            except Exception as e:
                st.error(f"Error processing uploaded medical report: {e}")

    except Exception as e:
        st.error(f"Error rendering Medical Report Upload page: {e}")