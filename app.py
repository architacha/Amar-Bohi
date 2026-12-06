import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(page_title="মুদি ভাইয়ের হিসাব-নিকাশ", layout="centered")

# Remove Streamlit's default padding so the app fills the screen
st.markdown(
    "<style>.block-container{padding:0!important;max-width:460px}</style>",
    unsafe_allow_html=True,
)

html = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")
components.html(html, height=900, scrolling=True)
