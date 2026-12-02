import pandas as pd
import streamlit as st

import calculator.graphics as graph
from calculator import (
	DEFAULT_ERROR,
	R2_AJ,
	get_stats,
	inputs,
	load_data,
	predict,
)
from components.footer import render_footer

df: pd.DataFrame = load_data()

st.title(body="Calculadora de Massa Corporal", icon=":material/calculate:")
st.space()

st.container(border=True).latex(
	body=r"\hat{Y} = -139{,}465 + 100{,}479(\text{Estatura}) + 0{,}855(\text{CC}) "
	r"- 0{,}039(\text{CT})"
)
st.space(size="medium")

m1, m2, m3, m4 = st.columns(4)
m1.metric("R² Ajustado", f"{R2_AJ:.3f} (73,4%)", border=True, icon=":material/percent:")
m2.metric(
	"Erro Padrão (s)",
	f"{DEFAULT_ERROR:.2f} kg",
	border=True,
	icon=":material/scatter_plot:",
)
m3.metric(label="Amostra Final (N)", value="458", border=True, icon=":material/table:")
m4.metric(
	label="Teste F (ANOVA)",
	value="422,13 (p < 0,001)",
	border=True,
	icon=":material/schema:",
)
st.divider()

st.subheader(body="Simulação de Novo Caso")
stats = get_stats()
stature, cc, ct, y_obs, has_y_obs = inputs(stats)
st.space()

y_pred = predict(stature, cc, ct)
pi_lower = y_pred - 1.96 * DEFAULT_ERROR
pi_upper = y_pred + 1.96 * DEFAULT_ERROR
bmi_pred = y_pred / (stature**2)

r1, r2, r3, r4 = st.columns(4)
r1.metric(
	"Massa Corporal Predita (Ŷ)", f"{y_pred:.2f} kg", icon=":material/target_check:"
)
r2.metric(
	"Intervalo de Predição (95%)",
	f"[{pi_lower:.1f} ; {pi_upper:.1f}] kg",
	icon=":material/align_justify_space_around:",
)
r3.metric("IMC Estimado", f"{bmi_pred:.1f} kg/m²", icon=":material/weight:")

if has_y_obs and y_obs is not None:
	residual = y_obs - y_pred
	z_res = residual / DEFAULT_ERROR
	r4.metric(
		"Resíduo (Y - Ŷ)",
		f"{residual:+.2f} kg",
		delta=f"Z = {z_res:+.2f} DP",
		delta_color="normal",
		icon=":material/scatter_plot:",
	)
else:
	r4.metric(
		"Margem de Erro (±1 s)", f"± {DEFAULT_ERROR:.2f} kg", icon=":material/margin:"
	)

graph.plot_obs_pred(df, y_pred, y_obs, has_y_obs, pi_lower, pi_upper)

render_footer()
