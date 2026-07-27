"""
app.py
--------
Main entry point for the AI Digital Twin for Personalized mRNA Vaccine
Simulation Using Machine Learning and Medical Report Analysis.

Run with:
    streamlit run app.py

This file sets up the page config, professional healthcare-themed CSS,
sidebar navigation, and dispatches to the correct page module.
"""

import streamlit as st

# Import each page's render function
from pages.home import render_home
from pages.csv_upload import render_csv_upload
from pages.manual_entry import render_manual_entry
from pages.medical_report_upload import render_medical_report_upload
from pages.dashboard import render_dashboard


def configure_page():
    """Sets Streamlit page config and injects custom CSS for a
    professional healthcare theme."""
    try:
        st.set_page_config(
            page_title="AI Digital Twin - mRNA Vaccine Simulation",
            page_icon="🧬",
            layout="wide",
            initial_sidebar_state="expanded",
        )

        # Custom CSS for a clean, professional healthcare look
        st.markdown(
            """
            <style>
                /* Main app background */
                .stApp {
                    background-color: #f4f9fb;
                }
                /* Sidebar styling */
                section[data-testid="stSidebar"] {
                    background-color: #0b3d59;
                }
                section[data-testid="stSidebar"] * {
                    color: #ffffff !important;
                }
                /* Metric cards */
                div[data-testid="stMetric"] {
                    background-color: #ffffff;
                    border: 1px solid #d6e4ea;
                    border-radius: 10px;
                    padding: 12px;
                    box-shadow: 0 1px 3px rgba(0,0,0,0.08);
                }
                /* Headings */
                h1, h2, h3 {
                    color: #0b3d59;
                }
                /* Buttons */
                .stButton>button {
                    background-color: #0b7285;
                    color: white;
                    border-radius: 8px;
                    border: none;
                }
                .stButton>button:hover {
                    background-color: #095a68;
                    color: white;
                }
            </style>
            """,
            unsafe_allow_html=True,
        )
    except Exception as e:
        st.error(f"Error configuring page: {e}")


def render_sidebar() -> str:
    """Renders the sidebar navigation and returns the selected page name."""
    try:
        with st.sidebar:
            st.markdown("## 🧬 AI Digital Twin")
            st.caption("mRNA Vaccine Simulation Platform")
            st.markdown("---")

            page = st.radio(
                "Navigate",
                [
                    "🏠 Home",
                    "📁 CSV Upload",
                    "✍️ Manual Entry",
                    "🖼️ Medical Report Upload",
                    "📊 Dashboard",
                ],
                label_visibility="collapsed",
            )

            st.markdown("---")
            st.caption(
                "⚠️ Educational demo only. Synthetic data & models. "
                "Not real medical advice."
            )
        return page
    except Exception as e:
        st.error(f"Error rendering sidebar: {e}")
        return "🏠 Home"


def main():
    """Main application dispatcher."""
    try:
        configure_page()
        selected_page = render_sidebar()

        # Route to the correct page render function based on sidebar selection
        if selected_page == "🏠 Home":
            render_home()
        elif selected_page == "📁 CSV Upload":
            render_csv_upload()
        elif selected_page == "✍️ Manual Entry":
            render_manual_entry()
        elif selected_page == "🖼️ Medical Report Upload":
            render_medical_report_upload()
        elif selected_page == "📊 Dashboard":
            render_dashboard()
        else:
            render_home()

    except Exception as e:
        st.error(f"A critical error occurred while running the application: {e}")


if __name__ == "__main__":
    main()
