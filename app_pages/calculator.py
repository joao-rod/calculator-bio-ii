import streamlit as st
from pandas.core.frame import DataFrame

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

df: DataFrame = load_data()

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
est, cc, ct, real_y, real_y_checkbox = inputs(stats)
st.space()

y_hat = predict(est, cc, ct)
ip_inf = y_hat - 1.96 * DEFAULT_ERROR
ip_sup = y_hat + 1.96 * DEFAULT_ERROR
imc_pred = y_hat / (est**2)

r1, r2, r3, r4 = st.columns(4)
r1.metric(
	"Massa Corporal Predita (Ŷ)", f"{y_hat:.2f} kg", icon=":material/target_check:"
)
r2.metric(
	"Intervalo de Predição (95%)",
	f"[{ip_inf:.1f} ; {ip_sup:.1f}] kg",
	icon=":material/align_justify_space_around:",
)
r3.metric("IMC Estimado", f"{imc_pred:.1f} kg/m²", icon=":material/weight:")

if real_y_checkbox:
	residue = real_y - y_hat
	z_res = residue / DEFAULT_ERROR
	r4.metric(
		"Resíduo (Y - Ŷ)",
		f"{residue:+.2f} kg",
		delta=f"Z = {z_res:+.2f} DP",
		delta_color="normal",
		icon=":material/scatter_plot:",
	)
else:
	r4.metric(
		"Margem de Erro (±1 s)", f"± {DEFAULT_ERROR:.2f} kg", icon=":material/margin:"
	)

graph.plot_obs_pred(df, y_hat, real_y, real_y_checkbox, ip_inf, ip_sup)


render_footer()
