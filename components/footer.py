from pathlib import Path

import streamlit as st

STATIC_DIR: Path = Path(__file__).resolve().parents[1] / "static"


def render_footer() -> None:
	st.markdown("---")
	st.space(size="large")

	with st.container(
		horizontal=True,
		horizontal_alignment="center",
		vertical_alignment="center",
		gap="large",
	):
		st.image(
			STATIC_DIR / "logo-ppgcs.png",
			width=80,
			link="https://www.ppgcs.unimontes.br/index.php/pt/",
		)
		st.image(
			STATIC_DIR / "logo-unimontes.png",
			width=100,
			link="https://www.unimontes.br/",
		)

	st.markdown(
		"""
		<div style="text-align: center;">
			Programa de Pós-Graduação em Ciências da Saúde (PPGCS)<br>
			Universidade Estadual de Montes Claros (Unimontes)
		</div>
		""",
		unsafe_allow_html=True,
	)
