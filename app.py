# ============================================================
# REACTOR LAB
# Packed-Bed Reactor Simulation and Performance Analysis
# Streamlit website - light green/blue engineering theme
# ============================================================

import io
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from calculations import calculate_reactor_results


# ------------------------------------------------------------
# 1. WEBSITE CONFIGURATION
# ------------------------------------------------------------
st.set_page_config(
    page_title="FTS Packed Bed Sim Lab",
    page_icon="assets/fts_reactor.png",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ------------------------------------------------------------
# 2. LIGHT GREEN / BLUE WEBSITE THEME
# ------------------------------------------------------------
st.markdown("""
<style>
/* Overall canvas and typography */
.stApp {
    background: linear-gradient(135deg, #F2FAF8 0%, #F8FBFC 52%, #EEF7F8 100%);
    color: #17384B;
}
.block-container {
    max-width: 1580px;
    padding-top: 1.35rem;
    padding-bottom: 2.5rem;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #E5F5F1 0%, #EFF8F7 100%);
    border-right: 1px solid #CFE6E1;
}
[data-testid="stSidebar"] * { color: #174657; }
h1, h2, h3, h4 { color: #123B55 !important; }
p, label, .stCaption { color: #506D7C; }

/* Sidebar navigation */
[data-testid="stSidebar"] [role="radiogroup"] label {
    background: rgba(255,255,255,0.58);
    border: 1px solid #D4EAE5;
    border-radius: 11px;
    padding: 9px 12px;
    margin-bottom: 7px;
}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background: linear-gradient(90deg, #15977F, #0E806F);
    border-color: #15977F;
}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) * {
    color: #FFFFFF !important;
}

/* Metric cards and forms */
div[data-testid="stMetric"] {
    background: rgba(255,255,255,0.94);
    border: 1px solid #D8EAE7;
    border-radius: 14px;
    padding: 15px 17px;
    box-shadow: 0 3px 12px rgba(27,74,83,0.045);
}
div[data-testid="stMetricLabel"] { color: #557482; }
div[data-testid="stMetricValue"] { color: #128574; }
div[data-testid="stForm"] {
    background: rgba(255,255,255,0.94);
    border: 1px solid #D8EAE7;
    border-radius: 16px;
    padding: 20px;
}

/* Primary action buttons */
div[data-testid="stFormSubmitButton"] button,
.stButton > button {
    background: #138A75 !important;
    color: #FFFFFF !important;
    border: 1px solid #138A75 !important;
    border-radius: 10px !important;
    min-height: 43px;
    font-weight: 650 !important;
    box-shadow: none !important;
}
div[data-testid="stFormSubmitButton"] button:hover,
.stButton > button:hover {
    background: #0D705F !important;
    border-color: #0D705F !important;
}
div[data-testid="stFormSubmitButton"] button p,
div[data-testid="stFormSubmitButton"] button span { color: #FFFFFF !important; }

/* Overview hero and module tiles */
.hero-panel {
    background: linear-gradient(112deg, #E2F5F0 0%, #F8FCFC 60%, #DCEFF5 100%);
    border: 1px solid #D2EAE6;
    border-radius: 20px;
    padding: 28px 30px;
    margin: 4px 0 22px 0;
    box-shadow: 0 5px 18px rgba(25,82,91,0.045);
}
.hero-kicker {
    color: #138A75;
    font-size: 0.78rem;
    font-weight: 750;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-bottom: 9px;
}
.hero-title {
    color: #123B55;
    font-size: clamp(1.8rem, 3vw, 2.65rem);
    font-weight: 760;
    line-height: 1.12;
    margin: 0 0 10px 0;
}
.hero-copy {
    color: #456577;
    font-size: 1.04rem;
    line-height: 1.55;
    max-width: 820px;
    margin: 0;
}
.section-heading {
    color: #123B55;
    font-size: 1.55rem;
    font-weight: 730;
    border-left: 5px solid #15977F;
    padding-left: 13px;
    margin: 24px 0 14px 0;
}
.module-card {
    background: rgba(255,255,255,0.95);
    border: 1px solid #D7EAE8;
    border-radius: 15px;
    padding: 18px 17px;
    min-height: 154px;
    height: 100%;
    box-shadow: 0 3px 10px rgba(25,82,91,0.035);
}
.module-number {
    display: inline-block;
    color: #FFFFFF;
    background: linear-gradient(135deg, #159B82, #087B70);
    border-radius: 50%;
    width: 31px;
    height: 31px;
    line-height: 31px;
    text-align: center;
    font-weight: 750;
    font-size: 0.83rem;
    margin-right: 8px;
}
.module-title {
    color: #173F56;
    font-size: 1.02rem;
    font-weight: 720;
}
.module-description {
    color: #587281;
    font-size: 0.91rem;
    line-height: 1.48;
    margin-top: 12px;
}
.status-panel {
    background: #E1F5EF;
    border: 1px solid #B9E4D9;
    border-radius: 13px;
    padding: 14px 17px;
    color: #126B5C;
    margin-top: 18px;
}
[data-testid="stDataFrame"] {
    background: #FFFFFF;
    border: 1px solid #D8EAE7;
    border-radius: 10px;
}
hr { border-color: #DCEAE7; }
</style>
""", unsafe_allow_html=True)


# ------------------------------------------------------------
# 3. SESSION STATE DEFAULTS
# ------------------------------------------------------------
if "reactor_inputs" not in st.session_state:
    st.session_state.reactor_inputs = None
if "reactor_results" not in st.session_state:
    st.session_state.reactor_results = None


# ------------------------------------------------------------
# 4. REUSABLE DISPLAY FUNCTIONS
# ------------------------------------------------------------
def page_header(title, description):
    st.caption("FTS Packed Bed Sim Lab")
    st.title(title)
    st.markdown(f"<p>{description}</p>", unsafe_allow_html=True)
    st.divider()


def make_figure(x, y_series, title, x_label, y_label):
    """Create a light-background engineering graph with green/blue curves."""
    fig, ax = plt.subplots(figsize=(8, 4.2))
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    for series in y_series:
        ax.plot(
            x,
            series["values"],
            color=series["color"],
            marker=series.get("marker", "o"),
            linewidth=2.4,
            markersize=5,
            label=series["label"]
        )

    ax.set_title(title, color="#173F52", fontsize=12, pad=12)
    ax.set_xlabel(x_label, color="#426273")
    ax.set_ylabel(y_label, color="#426273")
    ax.grid(True, color="#E5EEEC", linewidth=0.8)
    ax.tick_params(colors="#557482")
    for spine in ax.spines.values():
        spine.set_color("#DCE9E6")
    if len(y_series) > 1:
        ax.legend(frameon=False)
    fig.tight_layout()
    return fig


def build_results_table(results):
    """Combine the axial outputs from Tasks 3, 4 and 5 in one table."""
    task3 = results["task3"]
    task4 = results["task4"]
    task5 = results["task5"]

    return pd.DataFrame({
        "Axial position [m]": task3["axial_positions"],
        "FA [mol/s] (Task 4)": task4["FA_values"],
        "FB [mol/s] (Task 4)": task4["FB_values"],
        "CA [mol/m³] (Task 4)": task4["CA_values"],
        "CB [mol/m³] (Task 4)": task4["CB_values"],
        "Conversion [%] (Task 4)": task4["conversion_values"],
        "Temperature [K] (Task 5)": task5["temperature_values"],
    })


def show_performance_metrics(results):
    task2 = results["task2"]
    task4 = results["task4"]
    task5 = results["task5"]
    col1, col2, col3, col4 = st.columns([1, 1.25, 1, 1.1])
    col1.metric("Pressure drop", f"{task2['total_pressure_drop'] / 1000:.3f} kPa")
    col2.metric("Outlet A concentration", f"{task4['CA_values'][-1]:.3f} mol/m³")
    col3.metric("Final conversion", f"{task4['outlet_conversion']:.2f} %")
    col4.metric("Outlet temperature", f"{task5['temperature_values'][-1]:.2f} K")


def show_results(results):
    task2 = results["task2"]
    task3 = results["task3"]
    task4 = results["task4"]
    task5 = results["task5"]

    st.subheader("Simulation Performance")
    show_performance_metrics(results)

    st.divider()
    st.divider()
    st.subheader("Reactor Geometry")
    geometry = results["task1"]
    g1, g2, g3, g4 = st.columns(4)
    g1.metric("Cross-sectional area", f"{geometry['cross_sectional_area']:.6f} m²")
    g2.metric("Reactor volume", f"{geometry['reactor_volume']:.6f} m³")
    g3.metric("Solid bed volume", f"{geometry['solid_bed_volume']:.6f} m³")
    g4.metric("Void volume", f"{geometry['void_volume']:.6f} m³")

    st.divider()
    st.subheader("Pressure Drop Analysis ")
    c1, c2, c3 = st.columns(3)
    c1.metric("Viscous contribution", f"{task2['viscous_pressure_gradient']:.2f} Pa/m")
    c2.metric("Inertial contribution", f"{task2['inertial_pressure_gradient']:.2f} Pa/m")
    c3.metric("Total pressure gradient", f"{task2['total_pressure_gradient']:.2f} Pa/m")

    st.divider()
    st.subheader("Engineering Profiles")

    left, right = st.columns(2)
    with left:
        st.pyplot(make_figure(
            task3["axial_positions"],
            [{"values": task3["pressure_bar"], "label": "Pressure", "color": "#2586C5"}],
            "Pressure Distribution Along the Reactor",
            "Reactor length, z [m]",
            "Pressure [bar]"
        ), use_container_width=True)

    with right:
        st.pyplot(make_figure(
            task4["axial_positions"],
            [
                {"values": task4["CA_values"], "label": "Reactant A", "color": "#2586C5"},
                {"values": task4["CB_values"], "label": "Product B", "color": "#229B78", "marker": "s"}
            ],
            "Reactant and Product Concentration · Task 4",
            "Reactor length, z [m]",
            "Concentration [mol/m³]"
        ), use_container_width=True)

    left, right = st.columns(2)
    with left:
        st.pyplot(make_figure(
            task4["axial_positions"],
            [{"values": task4["conversion_values"], "label": "Conversion", "color": "#229B78"}],
            "Reactant A Conversion Along the Reactor",
            "Reactor length, z [m]",
            "Conversion [%]"
        ), use_container_width=True)

    with right:
        st.pyplot(make_figure(
            task5["axial_positions"],
            [{"values": task5["temperature_values"], "label": "Temperature", "color": "#2586C5"}],
            "Adiabatic Temperature Distribution · Task 5",
            "Reactor length, z [m]",
            "Temperature [K]"
        ), use_container_width=True)

    st.divider()
    st.subheader("Combined Axial Results Table")
    results_table = build_results_table(results)
    st.dataframe(
        results_table.style.format({column: "{:.5f}" for column in results_table.columns}),
        use_container_width=True,
        hide_index=True
    )

    # Downloads are intentionally placed after the on-screen previews.
    st.divider()
    st.subheader("Export Results")
    st.caption("The full calculation preview is shown above. Downloads are optional.")
    csv_data = results_table.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download results as CSV",
        data=csv_data,
        file_name="reactor_lab_results.csv",
        mime="text/csv"
    )

    excel_buffer = io.BytesIO()
    try:
        with pd.ExcelWriter(excel_buffer, engine="openpyxl") as writer:
            results_table.to_excel(writer, index=False, sheet_name="Axial Results")
        st.download_button(
            "Download results as Excel",
            data=excel_buffer.getvalue(),
            file_name="reactor_lab_results.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
    except ImportError:
        st.caption("Excel export requires openpyxl. CSV preview and export remain available.")


# ------------------------------------------------------------
# 5. SIDEBAR NAVIGATION
# ------------------------------------------------------------
with st.sidebar:
    st.markdown("# FTS Packed Bed Sim Lab")
    st.divider()

    page = st.radio(
        "Workspace",
        ["Overview", "Reactor Setup", "Results"],
        label_visibility="collapsed"
    )

    st.divider()
    reactor_image = Path(__file__).parent / "assets" / "fts_reactor.png"
    if reactor_image.exists():
        st.image(
            str(reactor_image),
            use_container_width=True
        )
    else:
        st.info("Add the reactor photograph to assets/fts_reactor.png.")



# ------------------------------------------------------------
# 6. OVERVIEW PAGE
# ------------------------------------------------------------
if page == "Overview":
    st.markdown("""
    <div class="hero-panel">
        <div class="hero-title">Packed-Bed Reactor Simulation</div>
        <p class="hero-copy">Configure operating conditions, run the engineering models and inspect the results directly in your browser.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Simulation Overview")
    st.write(
        "Reactor Lab brings together reactor geometry, Ergun pressure drop, "
        "axial pressure, first-order reaction, conversion and adiabatic temperature calculations."
    )

    if st.session_state.reactor_results is not None:
        show_performance_metrics(st.session_state.reactor_results)
        st.markdown(
            '<div class="status-panel"><strong>Simulation completed.</strong> '
            'Open Results to inspect all engineering graphs and the combined results table.</div>',
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            '<div class="status-panel"><strong>No simulation has been run yet.</strong> '
            'Open Reactor Setup and select Run Simulation to begin.</div>',
            unsafe_allow_html=True
        )

    st.markdown('<div class="section-heading">Calculation Modules</div>', unsafe_allow_html=True)
    modules = [
        ("01", "Reactor Geometry", "Radius, cross-sectional area, reactor volume, solid volume and void volume."),
        ("02", "Ergun Pressure Drop", "Viscous and inertial pressure-gradient contributions."),
        ("03", "Axial Pressure Profile", "Linear pressure distribution along the reactor."),
        ("04", "Reaction and Conversion", "Original first-order A → B molar-flow model solved with SciPy."),
        ("05", "Temperature Profile", "Original exponential concentration model and adiabatic energy balance."),
    ]
    rows = [st.columns(3), st.columns(2)]
    for index, (number, title, description) in enumerate(modules):
        row_index = 0 if index < 3 else 1
        col_index = index if index < 3 else index - 3
        with rows[row_index][col_index]:
            st.markdown(
                f'<div class="module-card">'
                f'<div><span class="module-number">{number}</span>'
                f'<span class="module-title">{title}</span></div>'
                f'<div class="module-description">{description}</div>'
                f'</div>',
                unsafe_allow_html=True
            )


# ------------------------------------------------------------
# 7. REACTOR SETUP PAGE
# ------------------------------------------------------------
elif page == "Reactor Setup":
    page_header(
        "Reactor Configuration",
        "Enter the original task parameters. Separate fields are retained where the original tasks use different assumptions."
    )

    with st.form("reactor_input_form"):
        st.subheader(" Reactor Geometry ")
        c1, c2, c3 = st.columns(3)
        with c1:
            reactor_length = st.number_input("Reactor length [m]", min_value=0.01, value=1.5, step=0.1)
        with c2:
            reactor_diameter = st.number_input("Reactor diameter [m]", min_value=0.001, value=0.1, step=0.01)
        with c3:
            particle_diameter = st.number_input("Particle diameter [m]", min_value=0.0001, value=0.003, step=0.0005, format="%.4f")
        c1, c2 = st.columns(2)
        with c1:
            bed_porosity = st.number_input("Bed porosity [-]", min_value=0.01, max_value=0.99, value=0.40, step=0.01)
        with c2:
            number_of_points = st.number_input("Axial calculation points [-]", min_value=2, max_value=1000, value=6, step=1)

        st.divider()
        st.subheader("Task 1 / Gas Properties and Operating Conditions")
        c1, c2, c3 = st.columns(3)
        with c1:
            gas_viscosity_task1 = st.number_input("Task 1 gas viscosity [Pa·s]", min_value=0.0000001, value=0.0000250, format="%.8f")
        with c2:
            gas_molecular_weight_task1 = st.number_input("Gas molecular weight [kg/mol]", min_value=0.000001, value=0.028, format="%.5f")
        with c3:
            inlet_pressure_task1_bar = st.number_input("Task 1 inlet pressure [bar]", min_value=0.01, value=10.0, step=0.5)
        c1, c2 = st.columns(2)
        with c1:
            inlet_temperature_task1 = st.number_input("Task 1 inlet temperature [K]", min_value=1.0, value=500.0, step=10.0)
        with c2:
            gas_molar_flow_task1 = st.number_input("Task 1 gas molar flow [mol/s]", min_value=0.000001, value=0.1, step=0.01, format="%.4f")

        st.divider()
        st.subheader("02 / Gas Properties and Flow · Tasks 2–3")
        st.caption("These defaults match the original Task 2 and Task 3 scripts.")
        c1, c2, c3 = st.columns(3)
        with c1:
            gas_density_ergun = st.number_input("Gas density [kg/m³]", min_value=0.0001, value=1.2, step=0.1, format="%.4f")
        with c2:
            gas_viscosity_ergun = st.number_input("Gas viscosity [Pa·s]", min_value=0.0000001, value=0.0000181, format="%.8f")
        with c3:
            superficial_velocity = st.number_input("Superficial velocity [m/s]", min_value=0.0, value=0.5, step=0.1)
        pressure_inlet_task3_bar = st.number_input("Task 3 inlet pressure [bar]", min_value=0.01, value=5.0, step=0.5)

        st.divider()
        st.subheader("03 / Reaction Model · Task 4")
        st.caption("Original molar-flow ODE model: A → B, with constant volumetric flow based on the ideal gas equation.")
        c1, c2, c3 = st.columns(3)
        with c1:
            gas_molar_flow_task4 = st.number_input("Total gas molar flow [mol/s]", min_value=0.000001, value=0.1, step=0.01, format="%.4f")
        with c2:
            inlet_pressure_task4_bar = st.number_input("Task 4 inlet pressure [bar]", min_value=0.01, value=10.0, step=0.5)
        with c3:
            inlet_temperature_task4 = st.number_input("Task 4 inlet temperature [K]", min_value=1.0, value=500.0, step=10.0)
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            mole_fraction_a = st.number_input("Mole fraction A [-]", min_value=0.0, max_value=1.0, value=0.50, step=0.05)
        with c2:
            mole_fraction_b = st.number_input("Mole fraction B [-]", min_value=0.0, max_value=1.0, value=0.0, step=0.05)
        with c3:
            mole_fraction_inert = st.number_input("Inert mole fraction [-]", min_value=0.0, max_value=1.0, value=0.50, step=0.05)
        with c4:
            reaction_rate_constant_task4 = st.number_input("Task 4 rate constant [s⁻¹]", min_value=0.0, value=0.02, step=0.001, format="%.4f")

        st.divider()
        st.subheader("04 / Thermal Model · Task 5")
        st.caption("Original exponential concentration profile and steady-state adiabatic energy balance.")
        c1, c2, c3 = st.columns(3)
        with c1:
            inlet_temperature_task5 = st.number_input("Task 5 inlet temperature [K]", min_value=1.0, value=500.0, step=10.0)
        with c2:
            mass_flow_rate = st.number_input("Mass flow rate [kg/s]", min_value=0.000001, value=0.01, format="%.6f")
        with c3:
            heat_capacity = st.number_input("Heat capacity [J/(kg·K)]", min_value=0.001, value=1000.0, step=50.0)
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            reaction_enthalpy = st.number_input("Reaction enthalpy [J/mol]", value=-80000.0, step=1000.0)
        with c2:
            reaction_rate_constant_task5 = st.number_input("Task 5 rate constant [s⁻¹]", min_value=0.0, value=0.002, step=0.001, format="%.4f")
        with c3:
            initial_concentration_task5 = st.number_input("Task 5 initial concentration [mol/m³]", min_value=0.0, value=2.0, step=0.1)
        with c4:
            superficial_velocity_task5 = st.number_input("Task 5 superficial velocity [m/s]", min_value=0.000001, value=0.5, step=0.1)

        st.divider()
        run_simulation = st.form_submit_button("▶  Run Simulation", use_container_width=True)

    if run_simulation:
        inputs = {
            "reactor_length": reactor_length,
            "reactor_diameter": reactor_diameter,
            "particle_diameter": particle_diameter,
            "bed_porosity": bed_porosity,
            "number_of_points": int(number_of_points),
            "gas_viscosity_task1": gas_viscosity_task1,
            "gas_molecular_weight_task1": gas_molecular_weight_task1,
            "inlet_pressure_task1_bar": inlet_pressure_task1_bar,
            "inlet_temperature_task1": inlet_temperature_task1,
            "gas_molar_flow_task1": gas_molar_flow_task1,
            "gas_density_ergun": gas_density_ergun,
            "gas_viscosity_ergun": gas_viscosity_ergun,
            "superficial_velocity": superficial_velocity,
            "pressure_inlet_task3_bar": pressure_inlet_task3_bar,
            "gas_molar_flow_task4": gas_molar_flow_task4,
            "inlet_pressure_task4_bar": inlet_pressure_task4_bar,
            "inlet_temperature_task4": inlet_temperature_task4,
            "mole_fraction_a": mole_fraction_a,
            "mole_fraction_b": mole_fraction_b,
            "mole_fraction_inert": mole_fraction_inert,
            "reaction_rate_constant_task4": reaction_rate_constant_task4,
            "inlet_temperature_task5": inlet_temperature_task5,
            "mass_flow_rate": mass_flow_rate,
            "heat_capacity": heat_capacity,
            "reaction_enthalpy": reaction_enthalpy,
            "reaction_rate_constant_task5": reaction_rate_constant_task5,
            "initial_concentration_task5": initial_concentration_task5,
            "superficial_velocity_task5": superficial_velocity_task5,
        }
        try:
            calculated = calculate_reactor_results(inputs)
            st.session_state.reactor_inputs = inputs
            st.session_state.reactor_results = calculated
            st.success("Simulation completed. Your graphs and results are ready.")
            st.write("Open **Results** in the sidebar to view the full engineering preview.")
        except Exception as error:
            st.error(f"Calculation could not be completed: {error}")


# ------------------------------------------------------------
# 8. RESULTS PAGE
# ------------------------------------------------------------
elif page == "Results":
    page_header(
        "Simulation Results",
        "Numerical results, engineering graphs and axial data preview."
    )
    if st.session_state.reactor_results is None:
        st.warning("No calculation results are available yet. Open Reactor Setup and run a simulation first.")
    else:
        results = st.session_state.reactor_results
        show_results(results)
