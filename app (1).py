from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Cinema Room",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Hide Streamlit's own chrome so only the cinema UI shows
st.markdown(
    """
    <style>
      #MainMenu, header, footer {visibility: hidden;}
      .stApp {background: #1a0e15;}
      .block-container {padding: 0.5rem 0.75rem 0 0.75rem; max-width: 1200px;}
      iframe {border: 0; border-radius: 20px;}
    </style>
    """,
    unsafe_allow_html=True,
)

html = (Path(__file__).parent / "player.html").read_text(encoding="utf-8")
components.html(html, height=780, scrolling=False)
