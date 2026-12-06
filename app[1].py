import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(page_title="Street Legends", page_icon="🏎️", layout="wide")
st.markdown("""
<style>
[data-testid="stAppViewContainer"] {background: radial-gradient(circle at top, #172536, #080d14 65%); color: white;}
[data-testid="stHeader"] {background: transparent;}
.block-container {padding-top: 1rem; max-width: 1500px;}
h1 {letter-spacing: 1px;}
</style>
""", unsafe_allow_html=True)

st.markdown("# 🏎️ STREET LEGENDS")
st.caption("OPEN-WORLD • MULTIPLAYER • 3D STREET RACING")
st.info("Prototype build: use Chrome on Android or desktop. For multiplayer, both players must open the same deployed game and exchange the room/peer code.")
game_file = Path(__file__).parent / "game.html"
components.html(game_file.read_text(encoding="utf-8"), height=790, scrolling=False)
st.caption("Prototype notice: this is an original browser-game starter, not a reproduction of CarX Street. Graphics and multiplayer depend on your device, browser, and internet connection.")
