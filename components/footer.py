from pathlib import Path

import streamlit as st

STATIC_DIR: Path = Path(__file__).resolve().parents[1] / "static"


def render_footer():
	st.markdown("---")
	st.space(size="large")

	col1, col2 = st.columns(spec=2, vertical_alignment="center")

	col1.container(horizontal_alignment="right").image(
		STATIC_DIR / "logo-ppgcs.png",
		width=100,
		link="https://www.ppgcs.unimontes.br/index.php/pt/",
	)
	
	col2.container(horizontal_alignment="left").image(
		image=STATIC_DIR / "logo-unimontes.png",
		width=120,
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
