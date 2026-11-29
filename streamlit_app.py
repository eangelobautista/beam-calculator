"""Structural Calculator - Streamlit app.

Shows the calculator page exactly as designed, so the output is unchanged.
Run:  pip install -r requirements.txt
      streamlit run streamlit_app.py
"""
from pathlib import Path
from PIL import Image
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Structural Calculator", page_icon=Image.open(Path(__file__).parent / "favicon.png"), layout="wide")

# Remove Streamlit's default padding/header so the calculator fills the page
st.markdown(
    """
    <style>
    header[data-testid="stHeader"], footer {display:none;}
    .block-container {padding: 0 !important; max-width: 100% !important;}
    </style>
    """,
    unsafe_allow_html=True,
)

html = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")
components.html(html, height=3000, scrolling=True)
