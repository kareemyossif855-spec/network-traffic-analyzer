"""
Network Traffic Load Analyzer
Calculus | Level One - Artificial Intelligence Mini-Projects
Specialization: Cybersecurity

Model:        y(x)  = -x^2 + 12x + 20     (x = time in minutes, y = load in % of teaching-scale capacity)
Derivative:   y'(x) = -2x + 12
Second deriv: y''(x) = -2

Run with:
    pip install streamlit numpy matplotlib pandas
    streamlit run network_traffic_analyzer.py
"""

import math

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st

# ----------------------------------------------------------------------------
# 1) Mathematical model
# ----------------------------------------------------------------------------
X_MIN, X_MAX = 0.0, 7.0  # simulation interval (minutes)


def load(x):
    """Modeled network load y(x) = -x^2 + 12x + 20."""
    return -(x**2) + 12 * x + 20


def d_load(x):
    """First derivative y'(x) = -2x + 12 (rate of change, % per minute)."""
    return -2 * x + 12


def d2_load(x):
    """Second derivative y''(x) = -2 (constant)."""
    return -2.0


def stationary_point():
    """Solve y'(x) = 0 -> -2x + 12 = 0 -> x = 6."""
    x_star = 12 / 2
    return x_star, load(x_star)


def crossing_times(threshold):
    """Times where y(x) = threshold: x^2 - 12x + (T - 20) = 0."""
    disc = 36 - (threshold - 20)  # = 56 - T
    if disc < 0:
        return []
    r = math.sqrt(disc)
    return sorted([6 - r, 6 + r])


# ----------------------------------------------------------------------------
# 2) Page setup + Header
# ----------------------------------------------------------------------------
st.set_page_config(page_title="Network Traffic Load Analyzer", page_icon="🌐", layout="wide")

st.title("🌐 Network Traffic Load Analyzer")
st.caption("Specialization: Cybersecurity  |  Calculus - Level One Mini-Project")

team = st.text_input("Team members", value="Member 1, Member 2, Member 3, Member 4, Member 5")
st.write(f"Team: {team}")

st.warning(
    "Educational simulation only. All values are simulated teaching data. "
    "This is not a real network monitor and requires no live network access."
)

st.divider()

# ----------------------------------------------------------------------------
# 3) Model panel
# ----------------------------------------------------------------------------
st.subheader("Model panel")
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown("Function")
    st.latex(r"y(x) = -x^2 + 12x + 20")
with c2:
    st.markdown("First derivative")
    st.latex(r"y'(x) = -2x + 12")
with c3:
    st.markdown("Second derivative")
    st.latex(r"y''(x) = -2")
st.caption("x = time (minutes), y = modeled network load (% of a teaching-scale capacity).")

# ----------------------------------------------------------------------------
# 4) Input panel
# ----------------------------------------------------------------------------
st.subheader("Input panel")
i1, i2 = st.columns(2)
with i1:
    x_sel = st.slider("Time x (minutes)", min_value=X_MIN, max_value=X_MAX, value=3.0, step=0.1)
with i2:
    threshold = st.number_input(
        "Congestion threshold (% of capacity)",
        min_value=0.0,
        max_value=100.0,
        value=50.0,
        step=1.0,
        help="Teaching threshold defined by the user. Load above this value triggers a congestion warning.",
    )

# Keep results after the button is pressed (Streamlit reruns the script on every change)
if "calculated" not in st.session_state:
    st.session_state.calculated = False

if st.button("Calculate", type="primary"):
    st.session_state.calculated = True

# ----------------------------------------------------------------------------
# 5) Results
# ----------------------------------------------------------------------------
if st.session_state.calculated:
    y_sel = load(x_sel)
    dy_sel = d_load(x_sel)
    x_star, y_star = stationary_point()
    kind = "Maximum" if d2_load(x_star) < 0 else "Minimum"

    # Alert level (green / amber / red)
    if y_sel > threshold:
        level, color, icon = "RED", "#d32f2f", "🔴"
    elif y_sel >= 0.8 * threshold:
        level, color, icon = "AMBER", "#f9a825", "🟠"
    else:
        level, color, icon = "GREEN", "#2e7d32", "🟢"

    # Trend label
    if abs(dy_sel) < 1.0:
        trend = "near peak"
    elif dy_sel > 0:
        trend = "increasing"
    else:
        trend = "decreasing"

    st.subheader("Results panel")
    r1, r2, r3, r4 = st.columns(4)
    r1.metric("Load y(x)", f"{y_sel:.2f} %")
    r2.metric("Rate of change y'(x)", f"{dy_sel:+.2f} % / min")
    r3.metric("Stationary point", f"x = {x_star:.1f} min")
    r4.metric(f"{kind} load", f"{y_star:.1f} %")

    # Alert box
    st.markdown(
        f"""
        <div style="background:{color};color:white;padding:14px 18px;border-radius:10px;
                    font-size:18px;font-weight:600;">
            {icon} Alert level: {level} &nbsp;|&nbsp; Trend: {trend}
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ------------------------------------------------------------------------
    # 6) Visualization
    # ------------------------------------------------------------------------
    st.subheader("Visualization")
    xs = np.linspace(X_MIN, X_MAX, 300)
    ys = load(xs)

    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.plot(xs, ys, linewidth=2, label="y(x) = -x² + 12x + 20")
    ax.axhline(threshold, color="red", linestyle="--", linewidth=1, label=f"Threshold = {threshold:.0f}%")
    ax.scatter([x_sel], [y_sel], color="orange", s=90, zorder=5, label=f"Selected: ({x_sel:.1f}, {y_sel:.1f})")
    ax.scatter([x_star], [y_star], color="green", marker="*", s=220, zorder=5,
               label=f"{kind}: ({x_star:.0f}, {y_star:.0f})")
    ax.set_xlabel("Time x (minutes)")
    ax.set_ylabel("Network load y (%)")
    ax.set_title("Simulated Network Load vs Time")
    ax.grid(alpha=0.3)
    ax.legend(loc="lower right")
    st.pyplot(fig)

    # ------------------------------------------------------------------------
    # 7) Decision message
    # ------------------------------------------------------------------------
    st.subheader("Decision message")
    if trend == "increasing":
        trend_msg = (
            f"At t = {x_sel:.1f} min the load is {y_sel:.1f}% and is rising by about "
            f"{dy_sel:.1f}% every minute."
        )
    elif trend == "decreasing":
        trend_msg = (
            f"At t = {x_sel:.1f} min the load is {y_sel:.1f}% and is falling by about "
            f"{abs(dy_sel):.1f}% every minute (it already passed its peak)."
        )
    else:
        trend_msg = (
            f"At t = {x_sel:.1f} min the load is {y_sel:.1f}% and is near its peak: "
            f"the rate of change is almost zero."
        )

    if level == "RED":
        status_msg = f"⚠️ Congestion warning: the load exceeds the {threshold:.0f}% threshold."
    elif level == "AMBER":
        status_msg = f"The load is close to the {threshold:.0f}% threshold. Keep watching."
    else:
        status_msg = f"The load is comfortably below the {threshold:.0f}% threshold."

    st.info(trend_msg + "\n\n" + status_msg)

    st.markdown(
        f"""
Stationary-point interpretation: solving y'(x) = 0 gives x = {x_star:.0f} min.
Since y''(x) = -2 < 0, this point is a maximum: the simulated load peaks at
{y_star:.0f}% at minute {x_star:.0f}. Before it, y'(x) > 0 (load rising);
after it, y'(x) < 0 (load falling).
        """
    )

    cross = [t for t in crossing_times(threshold) if X_MIN <= t <= X_MAX]
    if cross:
        times = " and ".join(f"{t:.2f} min" for t in cross)
        st.write(f"Threshold crossing (y = {threshold:.0f}%) inside the 0-7 min interval: at {times}.")
    else:
        st.write(f"Threshold crossing: the load never equals {threshold:.0f}% inside the 0-7 min interval.")

    # ------------------------------------------------------------------------
    # Sample data table
    # ------------------------------------------------------------------------
    with st.expander("Sample data (simulated educational data)"):
        xs_tbl = np.arange(0, 8)
        df = pd.DataFrame(
            {
                "Time x (min)": xs_tbl,
                "Load y (%)": load(xs_tbl),
                "Rate y' (% / min)": d_load(xs_tbl),
            }
        )
        st.dataframe(df, hide_index=True, use_container_width=True)

    # ------------------------------------------------------------------------
    # Limitations
    # ------------------------------------------------------------------------
    with st.expander("Model limitations"):
        st.markdown(
            """
- The model is a simple quadratic and is valid only for 0-7 minutes. Outside this range the load would become negative, which is not meaningful.
- Real network traffic depends on users, applications, time of day, and attacks, none of which are modeled here.
- This is a teaching tool, not a production network monitoring or intrusion-detection system.
            """
        )
else:
    st.info("Choose a time and a threshold, then press Calculate.")
