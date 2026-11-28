# ============================================================
# REACTOR LAB - CENTRAL CALCULATION ENGINE
# Connects the original engineering Tasks 1-5.
# The equations and task-specific assumptions are preserved.
# ============================================================

import math
import numpy as np
from scipy.integrate import solve_ivp


def calculate_reactor_results(inputs):
    """Run Tasks 1-5 and return results for the Streamlit interface.

    Task 2/3 retain their own gas properties and Task 3 inlet pressure.
    Task 4 retains its molar-flow-based first-order reaction model.
    Task 5 retains its separate exponential concentration model and
    adiabatic temperature ODE.
    """

    # --------------------------------------------------------
    # TASK 1: REACTOR INPUTS AND GEOMETRY
    # --------------------------------------------------------
    L = float(inputs.get("reactor_length", 1.5))
    D = float(inputs.get("reactor_diameter", 0.1))
    dp = float(inputs.get("particle_diameter", 0.003))
    eps = float(inputs.get("bed_porosity", 0.40))

    if L <= 0 or D <= 0 or dp <= 0:
        raise ValueError("Reactor length, diameter and particle diameter must be positive.")
    if not 0 < eps < 1:
        raise ValueError("Bed porosity must be between 0 and 1.")

    radius = D / 2
    area = math.pi * radius**2
    reactor_volume = area * L
    solid_bed_volume = reactor_volume * (1 - eps)
    void_volume = reactor_volume * eps

    # Task 1 gas and operating-condition values are retained as inputs
    # even where later tasks use their own separate values.
    task1_gas_viscosity = float(inputs.get("gas_viscosity_task1", 2.5e-5))
    task1_molecular_weight = float(inputs.get("gas_molecular_weight_task1", 0.028))
    task1_inlet_pressure_bar = float(inputs.get("inlet_pressure_task1_bar", 10.0))
    task1_inlet_temperature = float(inputs.get("inlet_temperature_task1", 500.0))
    task1_gas_molar_flow = float(inputs.get("gas_molar_flow_task1", 0.1))

    n_points = int(inputs.get("number_of_points", 6))
    if n_points < 2:
        raise ValueError("At least two axial positions are required.")
    z = np.linspace(0, L, n_points)

    # --------------------------------------------------------
    # TASK 2: ERGUN PRESSURE DROP
    # Original Task 2 gas properties and superficial velocity.
    # --------------------------------------------------------
    rho_ergun = float(inputs.get("gas_density_ergun", 1.2))
    mu_ergun = float(inputs.get("gas_viscosity_ergun", 1.81e-5))
    u_ergun = float(inputs.get("superficial_velocity", 0.5))

    if rho_ergun <= 0 or mu_ergun <= 0 or u_ergun < 0:
        raise ValueError("Gas density and viscosity must be positive; velocity cannot be negative.")

    viscous_gradient = (
        150 * mu_ergun * (1 - eps)**2
        / (eps**3 * dp**2)
        * u_ergun
    )
    inertial_gradient = (
        1.75 * rho_ergun * (1 - eps)
        / (eps**3 * dp)
        * u_ergun**2
    )
    total_gradient = viscous_gradient + inertial_gradient
    total_pressure_drop = total_gradient * L

    # --------------------------------------------------------
    # TASK 3: LINEAR AXIAL PRESSURE PROFILE
    # Original Task 3 uses a 5 bar inlet pressure by default.
    # P(z) = Pin - (dP/dz) * z
    # --------------------------------------------------------
    pressure_inlet_bar = float(inputs.get("pressure_inlet_task3_bar", 5.0))
    pressure_inlet_pa = pressure_inlet_bar * 100000
    pressure_pa = pressure_inlet_pa - total_gradient * z
    pressure_bar = pressure_pa / 100000

    # --------------------------------------------------------
    # TASK 4: FIRST-ORDER A -> B REACTION MODEL
    # Original molar-flow ODE model; constant Q based on ideal gas law.
    # --------------------------------------------------------
    gas_molar_flow = float(inputs.get("gas_molar_flow_task4", 0.1))
    pressure_task4_pa = float(inputs.get("inlet_pressure_task4_bar", 10.0)) * 1e5
    temperature_task4 = float(inputs.get("inlet_temperature_task4", 500.0))
    y_a0 = float(inputs.get("mole_fraction_a", 0.50))
    y_b0 = float(inputs.get("mole_fraction_b", 0.0))
    y_inert = float(inputs.get("mole_fraction_inert", 0.50))
    k_task4 = float(inputs.get("reaction_rate_constant_task4", 0.02))
    R = 8.314

    if gas_molar_flow <= 0 or pressure_task4_pa <= 0 or temperature_task4 <= 0:
        raise ValueError("Task 4 molar flow, pressure and temperature must be positive.")
    if min(y_a0, y_b0, y_inert) < 0 or not math.isclose(y_a0 + y_b0 + y_inert, 1.0, rel_tol=0, abs_tol=1e-8):
        raise ValueError("Task 4 mole fractions must be non-negative and sum to 1.0.")
    if k_task4 < 0:
        raise ValueError("Task 4 reaction rate constant cannot be negative.")

    FA0 = gas_molar_flow * y_a0
    FB0 = gas_molar_flow * y_b0
    inert_flow = gas_molar_flow * y_inert
    volumetric_flow = gas_molar_flow * R * temperature_task4 / pressure_task4_pa

    if FA0 <= 0 or volumetric_flow <= 0:
        raise ValueError("Task 4 requires a positive inlet molar flow of reactant A.")

    CA0_task4 = FA0 / volumetric_flow
    CB0_task4 = FB0 / volumetric_flow

    def reaction_model(axial_position, molar_flows):
        FA, FB = molar_flows
        CA = FA / volumetric_flow
        rate = k_task4 * CA
        dFA_dz = -area * rate
        dFB_dz = area * rate
        return [dFA_dz, dFB_dz]

    reaction_solution = solve_ivp(
        reaction_model,
        (0, L),
        [FA0, FB0],
        t_eval=z
    )
    if not reaction_solution.success:
        raise RuntimeError("Task 4 reaction calculation failed: " + reaction_solution.message)

    FA_values = reaction_solution.y[0]
    FB_values = reaction_solution.y[1]
    CA_values_task4 = FA_values / volumetric_flow
    CB_values_task4 = FB_values / volumetric_flow
    reaction_rate_values_task4 = k_task4 * CA_values_task4
    conversion_values = (FA0 - FA_values) / FA0 * 100

    # --------------------------------------------------------
    # TASK 5: ORIGINAL CONCENTRATION PROFILE + ADIABATIC ENERGY ODE
    # CA(z) = CA0 * exp(-k*z/u)
    # dT/dz = [(-Delta_Hr) * rA(z) * Ac] / [m_dot * Cp]
    # --------------------------------------------------------
    T_in = float(inputs.get("inlet_temperature_task5", 500.0))
    mass_flow = float(inputs.get("mass_flow_rate", 0.01))
    cp = float(inputs.get("heat_capacity", 1000.0))
    delta_hr = float(inputs.get("reaction_enthalpy", -80000.0))
    k_task5 = float(inputs.get("reaction_rate_constant_task5", 0.002))
    CA0_task5 = float(inputs.get("initial_concentration_task5", 2.0))
    u_task5 = float(inputs.get("superficial_velocity_task5", 0.5))

    if mass_flow <= 0 or cp <= 0 or u_task5 <= 0:
        raise ValueError("Task 5 mass flow, heat capacity and velocity must be positive.")
    if T_in <= 0 or CA0_task5 < 0 or k_task5 < 0:
        raise ValueError("Task 5 temperature must be positive; concentration and rate constant cannot be negative.")

    concentration_task5 = CA0_task5 * np.exp(-k_task5 * z / u_task5)
    reaction_rate_task5 = k_task5 * concentration_task5

    def temperature_balance(axial_position, temperature):
        local_concentration = CA0_task5 * np.exp(-k_task5 * axial_position / u_task5)
        local_rate = k_task5 * local_concentration
        dT_dz = ((-delta_hr) * local_rate * area) / (mass_flow * cp)
        return [dT_dz]

    temperature_solution = solve_ivp(
        fun=temperature_balance,
        t_span=(0, L),
        y0=[T_in],
        t_eval=z
    )
    if not temperature_solution.success:
        raise RuntimeError("Task 5 temperature calculation failed: " + temperature_solution.message)

    temperature_values = temperature_solution.y[0]

    # --------------------------------------------------------
    # RETURN ALL RESULTS FOR THE WEBSITE
    # --------------------------------------------------------
    return {
        "task1": {
            "reactor_radius": radius,
            "cross_sectional_area": area,
            "reactor_volume": reactor_volume,
            "solid_bed_volume": solid_bed_volume,
            "void_volume": void_volume,
            "gas_viscosity": task1_gas_viscosity,
            "gas_molecular_weight": task1_molecular_weight,
            "inlet_pressure_bar": task1_inlet_pressure_bar,
            "inlet_temperature": task1_inlet_temperature,
            "gas_molar_flow": task1_gas_molar_flow,
        },
        "task2": {
            "viscous_pressure_gradient": viscous_gradient,
            "inertial_pressure_gradient": inertial_gradient,
            "total_pressure_gradient": total_gradient,
            "total_pressure_drop": total_pressure_drop,
        },
        "task3": {
            "axial_positions": z,
            "pressure_pa": pressure_pa,
            "pressure_bar": pressure_bar,
            "inlet_pressure_bar": pressure_inlet_bar,
            "outlet_pressure_bar": pressure_bar[-1],
        },
        "task4": {
            "axial_positions": reaction_solution.t,
            "FA_values": FA_values,
            "FB_values": FB_values,
            "CA_values": CA_values_task4,
            "CB_values": CB_values_task4,
            "reaction_rate_values": reaction_rate_values_task4,
            "conversion_values": conversion_values,
            "FA0": FA0,
            "FB0": FB0,
            "inert_flow": inert_flow,
            "volumetric_flow_rate": volumetric_flow,
            "CA0": CA0_task4,
            "CB0": CB0_task4,
            "outlet_conversion": conversion_values[-1],
        },
        "task5": {
            "axial_positions": z,
            "concentration_values": concentration_task5,
            "reaction_rate_values": reaction_rate_task5,
            "temperature_values": temperature_values,
            "temperature_change": temperature_values - T_in,
        },
    }
