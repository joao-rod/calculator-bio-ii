from pathlib import Path

import streamlit as st

from components.footer import render_footer

README_PATH: Path = Path(__file__).resolve().parents[1] / "README.md"

readme: str = README_PATH.read_text(encoding="utf-8")
readme_body: str = readme.split('---\n\n<p align="center">')[0].strip()

st.markdown(body=readme_body, unsafe_allow_html=True)

render_footer()
