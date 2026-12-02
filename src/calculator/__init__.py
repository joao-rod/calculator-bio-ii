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
	"Estatura": 100.479,
	"CC": 0.855,
	"CT": -0.039,
}


@st.cache_data
def load_dataset(path: str) -> pd.DataFrame:
	df_aux, meta = pyreadstat.read_sav(path)
	outliers_idx = [i for i in [10, 43, 232, 235] if i in df_aux.index]  # ty: ignore[missing-union-attribute]
	df = df_aux.drop(index=outliers_idx).copy()  # ty: ignore[missing-union-attribute]

	return df


def load_data() -> pd.DataFrame:
	return load_dataset(DATA_PATH)


def get_stats() -> dict:
	df = load_data()
	stats = {}

	for key in COLUMNS:
		s = df[key].dropna()
		stats[key] = {
			"min": float(s.min()),
			"max": float(s.max()),
			"mean": float(s.mean()),
		}

	return stats


def sample_case() -> dict:
	df = load_data()[COLUMNS].dropna()
	row = df.sample(n=1).iloc[0]
	est = float(row["ESTATURA"] / 100 if row["ESTATURA"] > 3 else row["ESTATURA"])
	return {
		"est": round(est, 2),
		"cc": round(float(row["CC"]), 1),
		"ct": round(float(row["CT"]), 1),
		"massa": round(float(row["MASSA"]), 1),
	}


def inputs(stats):
	defaults = {
		"in_est": round(stats["ESTATURA"]["mean"], 2),
		"in_cc": round(stats["CC"]["mean"], 1),
		"in_ct": round(stats["CT"]["mean"], 1),
		"in_y_real": round(stats["MASSA"]["mean"], 1),
		"in_toggle_real": False,
	}

	for k, v in defaults.items():
		if k not in st.session_state:
			st.session_state[k] = v

	def on_sortear_caso():
		caso = sample_case()
		st.session_state["in_est"] = caso["est"]
		st.session_state["in_cc"] = caso["cc"]
		st.session_state["in_ct"] = caso["ct"]
		st.session_state["in_y_real"] = caso["massa"]
		st.session_state["in_toggle_real"] = True

	st.button(
		"Sortear caso da base", icon=":material/casino:", on_click=on_sortear_caso
	)
	c1, c2, c3, c4 = st.columns(4)
	ctrl1, ctrl2, _ = st.columns([2, 2, 4])

	est = c1.number_input(
		"Estatura (m)",
		min_value=stats["ESTATURA"]["min"],
		max_value=stats["ESTATURA"]["max"],
		step=0.01,
		format="%.2f",
		key="in_est",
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

	real_y_checkbox = ctrl1.toggle("Comparar com Y real", key="in_toggle_real")

	y_real = (
		c4.number_input(
			"Massa real (kg)",
			min_value=stats["MASSA"]["min"],
			max_value=stats["MASSA"]["max"],
			step=0.5,
			format="%.1f",
			key="in_y_real",
		)
		if real_y_checkbox
		else None
	)

	return (est, cc, ct, y_real, real_y_checkbox)


def predict(stature: float, cc: float, ct: float) -> float:
	return INTERCEPT + COEFS["Estatura"] * stature + COEFS["CC"] * cc + COEFS["CT"] * ct
