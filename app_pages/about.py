from pathlib import Path

import streamlit as st

README_PATH: Path = Path(__file__).resolve().parents[1] / "README.md"

readme: str = README_PATH.read_text(encoding="utf-8")
st.markdown(body=readme, unsafe_allow_html=True)
