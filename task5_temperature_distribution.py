
# ============================================================
# TASK 5: TEMPERATURE DISTRIBUTION IN A PACKED-BED REACTOR
# ============================================================


import numpy as np
# NumPy: Numerical calculations, mathematical functions,
# arrays and equally spaced axial positions.

import matplotlib.pyplot as plt
# Matplotlib: Creates graphs and plots.

from scipy.integrate import solve_ivp
# SciPy: Numerically solves ordinary differential equations (ODEs).
# solve_ivp = Solve Initial Value Problem.


# ------------------------------------------------------------
# 1. REACTOR INPUT PARAMETERS
# ------------------------------------------------------------

reactor_length = 1.5             # Reactor length (m)
reactor_diameter = 0.1           # Reactor diameter (m)

inlet_temperature = 500          # Inlet temperature (K)

number_of_points = 6             # Number of axial positions

mass_flow_rate = 0.01            # Mass flow rate (kg/s)
heat_capacity = 1000             # Specific heat capacity (J/kg.K)

reaction_enthalpy = -80000       # Reaction enthalpy (J/mol)
reaction_rate_constant = 0.002   # First-order rate constant (1/s)

initial_concentration = 2.0      # Inlet concentration (mol/m3)

superficial_velocity = 0.5       # Superficial gas velocity (m/s)


# ------------------------------------------------------------
# 2. REACTOR CROSS-SECTIONAL AREA
# ------------------------------------------------------------

cross_sectional_area = np.pi * reactor_diameter**2 / 4

print("Cross-sectional area:", cross_sectional_area, "m2")


# ------------------------------------------------------------
# 3. AXIAL POSITIONS
# ------------------------------------------------------------

# Divide the reactor into equally spaced axial positions.
#
# Formula:
# dz = L / (N - 1)
#
# L = Reactor length (m)
# N = Number of axial positions
# dz = Distance between two positions (m)

# np.linspace(0, 1.5, 6)
# Result: [0.0, 0.3, 0.6, 0.9, 1.2, 1.5]

axial_positions = np.linspace(
    0,
    reactor_length,
    number_of_points
)

# Calculate distance between consecutive positions.

position_step = reactor_length / (number_of_points - 1)

print("\nAxial positions:", axial_positions)
print("Position step:", position_step, "m")


# ------------------------------------------------------------
# 4. CONCENTRATION AND REACTION RATE
# ------------------------------------------------------------


# Formula:
# CA(z) = CA0 * exp(-k * z / u)
#
# CA0 = Initial concentration (mol/m3)
# k   = Reaction rate constant (1/s)
# z   = Axial position (m)
# u   = Superficial velocity (m/s)
#
# np.exp(): Calculates the exponential function e^x.


concentration_values = (
    initial_concentration
    * np.exp(
        -reaction_rate_constant
        * axial_positions
        / superficial_velocity
    )
)

# First-order reaction rate equation:
#
# rA(z) = k * CA(z)
#
# rA = Local reaction rate (mol/m3.s)

reaction_rate_values = (
    reaction_rate_constant
    * concentration_values
)


# ------------------------------------------------------------
# 5. ENERGY BALANCE FUNCTION
# ------------------------------------------------------------

# STEADY-STATE ADIABATIC ENERGY BALANCE:
#
# dT/dz = [(-Delta_Hr) * rA(z) * Ac] / [m_dot * Cp]
#
# Delta_Hr = Reaction enthalpy (J/mol)
# rA       = Reaction rate (mol/m3.s)
# Ac       = Reactor cross-sectional area (m2)
# m_dot    = Mass flow rate (kg/s)
# Cp       = Specific heat capacity (J/kg.K)
# dT/dz    = Temperature gradient (K/m)
#
# Boundary condition:
# T(z = 0) = T_inlet = 500 K
#
# Assumptions:
# 1. Steady-state operation.
# 2. Adiabatic reactor (no heat exchange with surroundings).
# 3. Constant mass flow rate.
# 4. Constant heat capacity.
# 5. Negligible axial heat conduction.
# 6. Simplified first-order reaction model.



def temperature_balance(z, temperature):

    # Calculate local reactant concentration.
    # CA(z) = CA0 * exp(-k*z/u)

    concentration = (
        initial_concentration
        * np.exp(
            -reaction_rate_constant
            * z
            / superficial_velocity
        )
    )

    # Calculate local reaction rate.
    # rA(z) = k * CA(z)

    reaction_rate = reaction_rate_constant * concentration

    # Calculate temperature gradient.
    # dT/dz = (-Delta_Hr * rA * Ac) / (mass_flow_rate * Cp)

    dT_dz = (
        (-reaction_enthalpy)
        * reaction_rate
        * cross_sectional_area
        / (mass_flow_rate * heat_capacity)
    )

    return [dT_dz]



# ------------------------------------------------------------
# 6. SOLVE THE ENERGY BALANCE
# ------------------------------------------------------------

initial_conditions = [inlet_temperature]

# solve_ivp(): Numerically integrates the energy balance.
#
# fun:
# Specifies the function containing our differential equation.
#
# t_span:
# Defines the integration range (0 to reactor_length).
# Here, t represents axial position z, NOT time.

# t_eval:
# Specifies the axial positions where we want the results.
# These positions come from the axial_positions array.


temperature_solution = solve_ivp(
    fun=temperature_balance,
    t_span=(0, reactor_length),
    y0=initial_conditions,
    t_eval=axial_positions
)


if not temperature_solution.success:
    raise RuntimeError(temperature_solution.message)

# Extract the calculated temperature values.

temperature_values = temperature_solution.y[0]


temperature_change = (
    temperature_values - inlet_temperature
)

print("\nTemperature change:", temperature_change)


# ------------------------------------------------------------
# 8. DISPLAY RESULTS
# ------------------------------------------------------------

print("\nTEMPERATURE DISTRIBUTION")
print("---------------------------------------------------")
print("Position (m) | Concentration (mol/m3) | Temperature (K)")
print("---------------------------------------------------")



for z, concentration, temperature in zip(
    axial_positions,
    concentration_values,
    temperature_values
):

    # f-string: Formats and displays the values.
    # :.2f = Displays two decimal places.
    # :.4f = Displays four decimal places.

    print(
        f"{z:10.2f} | "
        f"{concentration:20.4f} | "
        f"{temperature:14.4f}"
    )


# ------------------------------------------------------------
# 9. PLOT TEMPERATURE DISTRIBUTION
# ------------------------------------------------------------

# figsize: Defines graph width and height in inches.

plt.figure(figsize=(8, 5))

plt.plot(
    axial_positions,
    temperature_values,
    marker="o",
    label="Temperature profile"
)


plt.xlabel("Axial position (m)")
plt.ylabel("Temperature (K)")

plt.title("Temperature Distribution Along Packed Bed")


plt.grid(True)
plt.legend()


plt.tight_layout()


plt.show()
