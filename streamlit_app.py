from pathlib import Path

import streamlit as st
from streamlit.navigation.page import Page

st.set_page_config(
	page_title="Calculadora de Massa Corporal",
	page_icon=":material/weight:",
	layout="wide",
)

st.markdown(
	"""
    <style>
        .stMainBlockContainer {
            max-width: 1120px;
            margin-left: auto;
            margin-right: auto;
            padding-left: 2rem;
            padding-right: 2rem;
        }
    </style>
    """,
	unsafe_allow_html=True,
)

STATIC = Path(__file__).parent / "static"
st.logo(image=STATIC / "icon.svg", icon_image=STATIC / "icon.svg", size="large")

page: Page = st.navigation(
	pages=[
		st.Page(
			page="app_pages/calculator.py",
			title="Calculadora",
			icon=":material/calculate:",
			default=True,
		),
		st.Page(
			page="app_pages/about.py",
			title="Sobre",
			icon=":material/info:",
		),
	],
	position="top",
)

page.run()
