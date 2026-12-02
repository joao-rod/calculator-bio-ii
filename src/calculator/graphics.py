import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from calculator import (
	COLUMNS,
	DEFAULT_ERROR,
	predict,
)


def plot_obs_pred(
	df: pd.DataFrame,
	y_pred: float,
	y_obs: float | None,
	has_y_obs: bool,
	pi_lower: float,
	pi_upper: float,
) -> None:
	fig = go.Figure()

	data = df[COLUMNS].dropna().copy()

	data["y_pred"] = predict(
		data[COLUMNS[1]],
		data[COLUMNS[2]],
		data[COLUMNS[3]],
	)

	data["residual"] = data[COLUMNS[0]] - data["y_pred"]
	data["z_res"] = data["residual"] / DEFAULT_ERROR

	seg_x: list[float | None] = []
	seg_y: list[float | None] = []
	for yp, yo in zip(data["y_pred"], data[COLUMNS[0]]):
		seg_x.extend([yp, yp, None])
		seg_y.extend([yp, yo, None])

	fig.add_trace(
		go.Scatter(
			x=seg_x,
			y=seg_y,
			mode="lines",
			line=dict(color="rgba(150, 150, 150, 0.35)", width=1),
			name="Distância até a reta (Resíduos)",
			hoverinfo="skip",
		)
	)

	fig.add_trace(
		go.Scatter(
			x=data["y_pred"],
			y=data[COLUMNS[0]],
			mode="markers",
			name=f"Indivíduos da amostra (N={len(data)})",
			marker=dict(
				size=7,
				color=data["z_res"].abs(),
				colorscale="Blues",
				cmin=0,
				cmax=3,
				line=dict(width=0.5, color="black"),
			),
			customdata=np.c_[data["residual"], data["z_res"]],
			hovertemplate=(
				"Predito (Ŷ): %{x:.2f} kg<br>"
				"Observado (Y): %{y:.2f} kg<br>"
				"Resíduo: %{customdata[0]:+.2f} kg (Z=%{customdata[1]:+.2f})"
				"<extra></extra>"
			),
		)
	)

	min_lim = min(data["y_pred"].min(), data[COLUMNS[0]].min(), y_pred) - 5
	max_lim = max(data["y_pred"].max(), data[COLUMNS[0]].max(), y_pred) + 5

	fig.add_trace(
		go.Scatter(
			x=[min_lim, max_lim],
			y=[min_lim, max_lim],
			mode="lines",
			line=dict(color="royalblue", width=2.5),
			name="Linha de identidade (Y = Ŷ)",
		)
	)

	fig.add_trace(
		go.Scatter(
			x=[y_pred, y_pred],
			y=[pi_lower, pi_upper],
			mode="lines",
			line=dict(color="orange", width=3, dash="dot"),
			name="Intervalo de predição (95%)",
			hovertemplate="IP 95%: [%{y:.1f} kg]<extra></extra>",
		)
	)

	fig.add_trace(
		go.Scatter(
			x=[y_pred],
			y=[y_pred],
			mode="markers",
			marker=dict(
				symbol="circle-dot",
				size=18,
				color="orange",
				line=dict(width=1, color="black"),
			),
			name=f"Simulação — Predito ({y_pred:.1f} kg)",
			hovertemplate="Massa predita (Ŷ): %{y:.2f} kg<extra></extra>",
		)
	)

	if has_y_obs and y_obs is not None:
		fig.add_trace(
			go.Scatter(
				x=[y_pred, y_pred],
				y=[y_pred, y_obs],
				mode="lines",
				line=dict(color="crimson", width=3),
				name=f"Simulação — Resíduo ({y_obs - y_pred:+.1f} kg)",
				hoverinfo="skip",
			)
		)
		fig.add_trace(
			go.Scatter(
				x=[y_pred],
				y=[y_obs],
				mode="markers",
				marker=dict(
					symbol="diamond",
					size=13,
					color="crimson",
					line=dict(width=1, color="black"),
				),
				name=f"Simulação — Real ({y_obs:.1f} kg)",
				hovertemplate="Massa real (Y): %{y:.2f} kg<extra></extra>",
			)
		)

	fig.update_layout(
		title="Massa Corporal Observada (Y) vs. Predita (Ŷ) e Distância dos Resíduos",
		xaxis_title="Massa Corporal Predita — Ŷ (kg)",
		yaxis_title="Massa Corporal Observada — Y (kg)",
		height=550,
		legend=dict(orientation="h", y=-0.18),
		template="plotly",
	)

	st.plotly_chart(fig, use_container_width=True)
