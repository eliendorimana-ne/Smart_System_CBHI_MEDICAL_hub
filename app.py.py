import pathlib
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="RAMA & CBHI Hub", page_icon="🏥", layout="wide", initial_sidebar_state="collapsed")

# Remove Streamlit's own header, footer and padding so only the hub shows.
st.markdown(
    """
    <style>
      #MainMenu, header, footer {visibility: hidden; height: 0;}
      .block-container {padding: 0 !important; max-width: 100% !important;}
      iframe {border: 0; display: block;}
    </style>
    """,
    unsafe_allow_html=True,
)

html = pathlib.Path(__file__).with_name("hub.html").read_text(encoding="utf-8")
components.html(html, height=1500, scrolling=True)
