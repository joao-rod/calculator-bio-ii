from typing import Any

import pandas as pd
import pyreadstat
import streamlit as st

DATA_PATH = "data/massa_corp.sav"
INTERCEPT = -139.465
DEFAULT_ERROR = 9.95
R2_AJ = 0.734

COLUMNS: list[str] = [
	"MASSA",
	"ESTATURA",
	"CC",
	"CT",
]

COEFS: dict[str, float] = {
	"stature": 100.479,
	"CC": 0.855,
	"CT": -0.039,
}


@st.cache_data
def load_dataset(path: str) -> pd.DataFrame:
	df_aux, _ = pyreadstat.read_sav(path)
	outliers_idx = [i for i in [10, 43, 232, 235] if i in df_aux.index]  # ty: ignore[missing-union-attribute]
	return df_aux.drop(index=outliers_idx).copy()  # ty: ignore[missing-union-attribute]


def load_data() -> pd.DataFrame:
	return load_dataset(DATA_PATH)


def get_stats() -> dict[str, dict[str, float]]:
	df = load_data()
	stats: dict[str, dict[str, float]] = {}

	for key in COLUMNS:
		s = df[key].dropna()
		stats[key] = {
			"min": float(s.min()),
			"max": float(s.max()),
			"mean": float(s.mean()),
		}

	return stats


def sample_case() -> dict[str, float]:
	df = load_data()[COLUMNS].dropna()
	row = df.sample(n=1).iloc[0]
	raw_stature = float(row["ESTATURA"])
	stature = raw_stature / 100 if raw_stature > 3 else raw_stature
	return {
		"stature": round(stature, 2),
		"cc": round(float(row["CC"]), 1),
		"ct": round(float(row["CT"]), 1),
		"mass": round(float(row["MASSA"]), 1),
	}


def inputs(
	stats: dict[str, dict[str, float]],
) -> tuple[float, float, float, float | None, bool]:
	defaults: dict[str, Any] = {
		"in_stature": round(stats["ESTATURA"]["mean"], 2),
		"in_cc": round(stats["CC"]["mean"], 1),
		"in_ct": round(stats["CT"]["mean"], 1),
		"in_y_obs": round(stats["MASSA"]["mean"], 1),
		"in_toggle_obs": False,
	}

	for k, v in defaults.items():
		if k not in st.session_state:
			st.session_state[k] = v

	def on_sample_case() -> None:
		case = sample_case()
		st.session_state["in_stature"] = case["stature"]
		st.session_state["in_cc"] = case["cc"]
		st.session_state["in_ct"] = case["ct"]
		st.session_state["in_y_obs"] = case["mass"]
		st.session_state["in_toggle_obs"] = True

	btn_col, toggle_col, _ = st.columns([2, 2, 4])
	btn_col.button(
		"Sortear caso da base", icon=":material/casino:", on_click=on_sample_case
	)
	has_y_obs = toggle_col.toggle("Comparar com Y real", key="in_toggle_obs")

	c1, c2, c3, c4 = st.columns(4)

	stature = c1.number_input(
		"Estatura (m)",
		min_value=stats["ESTATURA"]["min"],
		max_value=stats["ESTATURA"]["max"],
		step=0.01,
		format="%.2f",
		key="in_stature",
	)
	cc = c2.number_input(
		"Cintura (cm)",
		min_value=stats["CC"]["min"],
		max_value=stats["CC"]["max"],
		step=0.5,
		format="%.1f",
		key="in_cc",
	)
	ct = c3.number_input(
		"Colesterol Total (mg/dL)",
		min_value=stats["CT"]["min"],
		max_value=stats["CT"]["max"],
		step=1.0,
		format="%.1f",
		key="in_ct",
	)

	y_obs = (
		c4.number_input(
			"Massa real (kg)",
			min_value=stats["MASSA"]["min"],
			max_value=stats["MASSA"]["max"],
			step=0.5,
			format="%.1f",
			key="in_y_obs",
		)
		if has_y_obs
		else None
	)

	return (stature, cc, ct, y_obs, has_y_obs)


def predict(stature: float, cc: float, ct: float) -> float:
	return INTERCEPT + COEFS["stature"] * stature + COEFS["CC"] * cc + COEFS["CT"] * ct
