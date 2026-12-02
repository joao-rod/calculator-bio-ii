import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from calculator import (
	COLUMNS,
	DEFAULT_ERROR,
	predict,
)


def plot_obs_pred(df: pd.DataFrame, y_hat, y_real, tem_y_real, ip_inf, ip_sup) -> None:
	fig = go.Figure()

	data = df[COLUMNS].dropna().copy()

	data["y_hat"] = predict(
		data[COLUMNS[1]],
		data[COLUMNS[2]],
		data[COLUMNS[3]],
	)

	data["residue"] = data[COLUMNS[0]] - data["y_hat"]
	data["z_res"] = data["residue"] / DEFAULT_ERROR

	seg_x, seg_y = [], []
	for yh, yr in zip(data["y_hat"], data[COLUMNS[0]]):
		seg_x.extend([yh, yh, None])
		seg_y.extend([yh, yr, None])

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
			x=data["y_hat"],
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
			customdata=np.c_[data["residue"], data["z_res"]],
			hovertemplate=(
				"Predito (Ŷ): %{x:.2f} kg<br>"
				"Observado (Y): %{y:.2f} kg<br>"
				"""
				Resíduo: %{customdata[0]:+.2f} kg (Z=%{customdata[1]:+.2f})
				<extra></extra>
				"""
			),
		)
	)
	lim_min = min(data["y_hat"].min(), data[COLUMNS[0]].min(), y_hat) - 5
	lim_max = max(data["y_hat"].max(), data[COLUMNS[0]].max(), y_hat) + 5

	fig.add_trace(
		go.Scatter(
			x=[lim_min, lim_max],
			y=[lim_min, lim_max],
			mode="lines",
			line=dict(color="royalblue", width=2.5),
			name="Reta de Predição (Y = Ŷ)",
		)
	)

	fig.add_trace(
		go.Scatter(
			x=[y_hat, y_hat],
			y=[ip_inf, ip_sup],
			mode="lines",
			line=dict(color="orange", width=3, dash="dot"),
			name="Intervalo de Predição 95% (Novo)",
		)
	)

	fig.add_trace(
		go.Scatter(
			x=[y_hat],
			y=[y_hat],
			mode="markers",
			marker=dict(
				symbol="circle-dot",
				size=18,
				color="orange",
				line=dict(width=1, color="black"),
			),
			name=f"Predito Novo ({y_hat:.1f} kg)",
		)
	)

	if tem_y_real:
		fig.add_trace(
			go.Scatter(
				x=[y_hat, y_hat],
				y=[y_hat, y_real],
				mode="lines",
				line=dict(color="crimson", width=3),
				name=f"Resíduo Novo ({y_real - y_hat:+.1f} kg)",
			)
		)
		fig.add_trace(
			go.Scatter(
				x=[y_hat],
				y=[y_real],
				mode="markers",
				marker=dict(
					symbol="diamond",
					size=13,
					color="crimson",
					line=dict(width=1, color="black"),
				),
				name=f"Observado Novo ({y_real:.1f} kg)",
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
