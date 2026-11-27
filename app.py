import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="ChemSense | Virtual Lab & Water Quality Analyser",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- CUSTOM STYLING (MATCHING YOUR POSTER THEME) ---
st.markdown(
    """
    <style>
    .main-title {
        font-size: 2.6rem;
        font-weight: 800;
        color: #00D4FF;
        margin-bottom: 0;
    }
    .sub-title {
        font-size: 1.15rem;
        color: #B0C4DE;
        margin-top: 0;
        margin-bottom: 1.5rem;
    }
    .status-safe {
        background-color: #0D3B2E;
        border: 1px solid #00E676;
        color: #00E676;
        padding: 12px 18px;
        border-radius: 10px;
        font-weight: 700;
        font-size: 1.2rem;
        text-align: center;
    }
    .status-warn {
        background-color: #3B2E0D;
        border: 1px solid #FFD600;
        color: #FFD600;
        padding: 12px 18px;
        border-radius: 10px;
        font-weight: 700;
        font-size: 1.2rem;
        text-align: center;
    }
    .status-danger {
        background-color: #3B0D14;
        border: 1px solid #FF5252;
        color: #FF5252;
        padding: 12px 18px;
        border-radius: 10px;
        font-weight: 700;
        font-size: 1.2rem;
        text-align: center;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- SIDEBAR NAVIGATION ---
with st.sidebar:
    st.title("🧪 ChemSense")
    st.caption("Bridging Chemistry with Smart Technology")
    st.divider()
    page = st.radio(
        "Navigate Platform",
        [
            "💧 Smart Water Quality Analyser",
            "⚗️ Virtual Chemistry Lab",
            "ℹ️ About ChemSense",
        ],
    )
    st.divider()
    st.markdown(
        "**Applications:**\n"
        "- Education & Research\n"
        "- Environmental Monitoring\n"
        "- Public Health"
    )

# --- HEADER ---
st.markdown('<p class="main-title">🧪 ChemSense</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="sub-title">Interactive Virtual Chemistry Lab & Smart Water Quality Analyser — Explore • Analyse • Learn • Live Better</p>',
    unsafe_allow_html=True,
)


# =========================================================
# MODULE 1: SMART WATER QUALITY ANALYSER
# =========================================================
def evaluate_water_quality(ph: float, tds: float, temp: float) -> dict:
    issues = []
    score = 100

    # pH Check (WHO standard: 6.5 - 8.5)
    if ph < 6.5:
        issues.append(f"Acidic pH ({ph}) — below safe drinking range (6.5–8.5). May corrode pipes.")
        score -= int((6.5 - ph) * 20)
    elif ph > 8.5:
        issues.append(f"Alkaline pH ({ph}) — above safe drinking range (6.5–8.5). May cause bitter taste.")
        score -= int((ph - 8.5) * 20)

    # TDS Check (WHO / BIS standard: < 300 ideal, < 500 acceptable)
    if tds > 500:
        issues.append(f"High TDS ({tds} ppm) — exceeds 500 ppm limit. RO filtration recommended.")
        score -= min(45, int((tds - 500) / 15))
    elif tds > 300:
        issues.append(f"Moderate TDS ({tds} ppm) — acceptable, though optimal is under 300 ppm.")
        score -= 10
    elif tds < 50:
        issues.append(f"Very Low TDS ({tds} ppm) — lacks essential natural minerals.")
        score -= 10

    # Temperature Check (Ideal cool drinking water: 10°C - 25°C)
    if temp > 30:
        issues.append(f"Elevated Temperature ({temp}°C) — promotes microbial growth and lowers dissolved oxygen.")
        score -= int((temp - 30) * 2)
    elif temp < 5:
        issues.append(f"Very Cold Temperature ({temp}°C) — sensor readings may require thermal compensation.")

    score = max(0, min(100, score))

    if score >= 80 and not any("exceeds" in i or "below" in i or "above" in i for i in issues):
        verdict = "Safe"
        level = "safe"
    elif score >= 55:
        verdict = "Caution — Needs Filtration / Adjustment"
        level = "warn"
    else:
        verdict = "Unsafe — Do Not Consume Untreated"
        level = "danger"

    return {"verdict": verdict, "level": level, "score": score, "issues": issues}


if page == "💧 Smart Water Quality Analyser":
    st.subheader("💧 Smart Water Quality Analyser")
    st.write("Adjust sensor inputs or load a sample preset to evaluate water purity in real time.")

    # Quick Presets
    preset_col1, preset_col2, preset_col3, preset_col4 = st.columns(4)
    if "ph" not in st.session_state:
        st.session_state.ph = 7.1
        st.session_state.tds = 120
        st.session_state.temp = 24.0

    with preset_col1:
        if st.button("Load Safe Tap Water (Poster Default)", use_container_width=True):
            st.session_state.ph = 7.1
            st.session_state.tds = 120
            st.session_state.temp = 24.0
    with preset_col2:
        if st.button("Load Hard Borewell Water", use_container_width=True):
            st.session_state.ph = 8.3
            st.session_state.tds = 780
            st.session_state.temp = 27.5
    with preset_col3:
        if st.button("Load Acidic Rainwater", use_container_width=True):
            st.session_state.ph = 5.4
            st.session_state.tds = 35
            st.session_state.temp = 21.0
    with preset_col4:
        if st.button("Load Industrial Runoff", use_container_width=True):
            st.session_state.ph = 9.4
            st.session_state.tds = 1150
            st.session_state.temp = 35.0

    st.divider()

    left_col, right_col = st.columns([1.1, 1.4])

    with left_col:
        st.markdown("#### Sensor Parameters")
        ph_val = st.slider("pH Level (0 – 14)", 0.0, 14.0, float(st.session_state.ph), 0.1)
        tds_val = st.slider("TDS — Total Dissolved Solids (ppm)", 0, 1500, int(st.session_state.tds), 5)
        temp_val = st.slider("Temperature (°C)", 0.0, 50.0, float(st.session_state.temp), 0.5)

        st.session_state.ph = ph_val
        st.session_state.tds = tds_val
        st.session_state.temp = temp_val

    result = evaluate_water_quality(ph_val, tds_val, temp_val)

    with right_col:
        st.markdown("#### Real-Time Diagnostic Output")
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("pH Level", f"{ph_val:.1f}", delta="Ideal: 6.5–8.5", delta_color="off")
        m2.metric("TDS", f"{tds_val} ppm", delta="Limit: 500 ppm", delta_color="off")
        m3.metric("Temperature", f"{temp_val:.1f} °C", delta="Ideal: 10–25°C", delta_color="off")
        m4.metric("Purity Score", f"{result['score']}/100")

        if result["level"] == "safe":
            st.markdown(f'<div class="status-safe">✅ Water Quality: {result["verdict"]}</div>', unsafe_allow_html=True)
        elif result["level"] == "warn":
            st.markdown(f'<div class="status-warn">⚠️ Water Quality: {result["verdict"]}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="status-danger">🚨 Water Quality: {result["verdict"]}</div>', unsafe_allow_html=True)

        st.markdown("#### Parameter Breakdown & Recommendations")
        if not result["issues"]:
            st.success("All parameters fall within WHO / BIS safe drinking water standards.")
        else:
            for issue in result["issues"]:
                st.warning(issue)

        # Gauge Chart for Purity Score
        fig_gauge = go.Figure(
            go.Indicator(
                mode="gauge+number",
                value=result["score"],
                title={"text": "Overall Water Purity Index"},
                gauge={
                    "axis": {"range": [0, 100]},
                    "bar": {"color": "#00D4FF"},
                    "steps": [
                        {"range": [0, 55], "color": "#5C1A22"},
                        {"range": [55, 80], "color": "#5C491A"},
                        {"range": [80, 100], "color": "#134E3A"},
                    ],
                },
            )
        )
        fig_gauge.update_layout(height=260, margin=dict(l=20, r=20, t=40, b=10))
        st.plotly_chart(fig_gauge, use_container_width=True)

        # Downloadable CSV Report
        report_df = pd.DataFrame(
            [
                {
                    "pH": ph_val,
                    "TDS_ppm": tds_val,
                    "Temperature_C": temp_val,
                    "Purity_Score": result["score"],
                    "Status": result["verdict"],
                    "Notes": "; ".join(result["issues"]) if result["issues"] else "Safe",
                }
            ]
        )
        st.download_button(
            "📥 Download Water Quality Report (CSV)",
            data=report_df.to_csv(index=False),
            file_name="chemsense_water_report.csv",
            mime="text/csv",
        )


# =========================================================
# MODULE 2: VIRTUAL CHEMISTRY LAB
# =========================================================
elif page == "⚗️ Virtual Chemistry Lab":
    st.subheader("⚗️ Virtual Chemistry Lab")
    st.write("Perform safe, interactive experiments with real-time chemical insights.")

    tab1, tab2 = st.tabs(["🧪 Acid–Base Titration Simulator", "🔥 Reaction Mixer & Equation Lab"])

    # --- TAB 1: TITRATION SIMULATOR ---
    with tab1:
        st.markdown("#### Strong Acid (HCl) vs. Strong Base (NaOH) Titration")
        c1, c2 = st.columns([1, 2])

        with c1:
            acid_conc = st.number_input("HCl Concentration (M)", min_value=0.01, max_value=2.0, value=0.10, step=0.01)
            acid_vol = st.number_input("HCl Volume in Flask (mL)", min_value=5.0, max_value=100.0, value=25.0, step=5.0)
            base_conc = st.number_input("NaOH Titrant Concentration (M)", min_value=0.01, max_value=2.0, value=0.10, step=0.01)
            base_added = st.slider("Volume of NaOH Added from Burette (mL)", 0.0, 60.0, 12.5, 0.5)

            equiv_vol = (acid_conc * acid_vol) / base_conc
            st.info(f"**Equivalence Point:** {equiv_vol:.2f} mL of NaOH")

        def compute_titration_ph(v_base: float) -> float:
            moles_h = acid_conc * (acid_vol / 1000.0)
            moles_oh = base_conc * (v_base / 1000.0)
            total_vol_l = (acid_vol + v_base) / 1000.0

            if np.isclose(moles_h, moles_oh, atol=1e-7):
                return 7.0
            elif moles_h > moles_oh:
                h_conc = (moles_h - moles_oh) / total_vol_l
                return float(-np.log10(max(h_conc, 1e-14)))
            else:
                oh_conc = (moles_oh - moles_h) / total_vol_l
                poh = -np.log10(max(oh_conc, 1e-14))
                return float(14.0 - poh)

        current_ph = compute_titration_ph(base_added)

        # Indicator Color (Phenolphthalein)
        if current_ph < 8.2:
            indicator_state = "Colorless (Acidic / Near-Neutral)"
            beaker_color = "#DCEEFF"
        elif current_ph <= 10.0:
            indicator_state = "Faint Pink (Endpoint Reached!)"
            beaker_color = "#FF99CC"
        else:
            indicator_state = "Deep Magenta (Excess Base)"
            beaker_color = "#E60073"

        with c2:
            k1, k2 = st.columns(2)
            k1.metric("Current Solution pH", f"{current_ph:.2f}")
            k2.metric("Phenolphthalein Indicator", indicator_state)

            st.markdown(
                f"""
                <div style="background-color:{beaker_color}; color:#111; padding:14px; border-radius:10px; text-align:center; font-weight:700; margin-bottom:12px;">
                    Virtual Flask Appearance: {indicator_state}
                </div>
                """,
                unsafe_allow_html=True,
            )

            vols = np.linspace(0, 60, 200)
            phs = [compute_titration_ph(v) for v in vols]
            df_curve = pd.DataFrame({"NaOH Added (mL)": vols, "pH": phs})

            fig_titration = px.line(
                df_curve,
                x="NaOH Added (mL)",
                y="pH",
                title="Real-Time Titration Curve",
            )
            fig_titration.add_scatter(
                x=[base_added],
                y=[current_ph],
                mode="markers",
                marker=dict(size=12, color="#FF5252"),
                name="Current State",
            )
            fig_titration.update_layout(height=320)
            st.plotly_chart(fig_titration, use_container_width=True)

    # --- TAB 2: REACTION MIXER ---
    with tab2:
        st.markdown("#### Safe Virtual Reagent Mixer")
        reactions = {
            "Hydrochloric Acid (HCl) + Sodium Hydroxide (NaOH)": {
                "equation": "HCl (aq) + NaOH (aq) → NaCl (aq) + H₂O (l)",
                "type": "Neutralization (Exothermic)",
                "observation": "Temperature rises slightly; colorless salt water solution forms.",
                "safety": "Wear goggles in real lab; completely safe in virtual simulation.",
            },
            "Copper(II) Sulfate (CuSO₄) + Iron Nail (Fe)": {
                "equation": "Fe (s) + CuSO₄ (aq) → FeSO₄ (aq) + Cu (s)",
                "type": "Single Displacement (Redox)",
                "observation": "Blue solution turns pale green; reddish-brown copper deposits on iron.",
                "safety": "Avoid ingesting copper salts; dispose of heavy metal solutions properly.",
            },
            "Silver Nitrate (AgNO₃) + Sodium Chloride (NaCl)": {
                "equation": "AgNO₃ (aq) + NaCl (aq) → AgCl (s)↓ + NaNO₃ (aq)",
                "type": "Double Displacement (Precipitation)",
                "observation": "Instant curdy white precipitate of Silver Chloride forms.",
                "safety": "AgNO₃ stains skin dark brown upon exposure to light.",
            },
            "Sodium Bicarbonate (NaHCO₃) + Acetic Acid (CH₃COOH)": {
                "equation": "NaHCO₃ (s) + CH₃COOH (aq) → CH₃COONa (aq) + H₂O (l) + CO₂ (g)↑",
                "type": "Acid–Carbonate Effervescence",
                "observation": "Brisk fizzing and bubbling as carbon dioxide gas escapes; flask cools slightly (endothermic).",
                "safety": "Non-toxic classroom reaction.",
            },
        }

        selected_rxn = st.selectbox("Select Reagents to Mix:", list(reactions.keys()))
        if st.button("⚗️ Run Virtual Reaction", type="primary"):
            rxn = reactions[selected_rxn]
            st.success("Reaction Completed!")
            st.markdown(f"**Balanced Chemical Equation:** `{rxn['equation']}`")
            st.markdown(f"**Reaction Type:** {rxn['type']}")
            st.markdown(f"**Visual Observation:** {rxn['observation']}")
            st.info(f"**Lab Safety Note:** {rxn['safety']}")


# =========================================================
# MODULE 3: ABOUT CHEMSENSE
# =========================================================
else:
    st.subheader("ℹ️ About ChemSense")
    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown(
            """
            ### What is ChemSense?
            A smart and interactive platform that combines a **Virtual Chemistry Lab** for safe,
            hands-on learning and a **Smart Water Quality Analyser** to check the purity of water in real time.

            ### How It Works
            1. **Access the Platform** via browser
            2. **Perform Virtual Experiments or Analyse Water**
            3. **Get Results & Insights** instantly
            """
        )
    with col_b:
        st.markdown(
            """
            ### Why ChemSense?
            - ✅ Safe & Cost-Effective Learning
            - ✅ Real-Time Water Analysis
            - ✅ User-Friendly Interface
            - ✅ Supports Education & Health

            ### Our Vision
            *A smarter, safer and more informed world — through the power of ChemSense.*
            """
        )