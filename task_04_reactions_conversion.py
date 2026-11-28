
# ============================================================
# PROJECT: Python-Based Packed-Bed Reactor Simulation
# TASK 4: Reactions, Concentration and Conversion
#
# PURPOSE:
# 1. Define a simple chemical reaction A -> B.
# 2. Calculate the reaction rate.
# 3. Calculate reactant A consumption along the reactor.
# 4. Calculate product B formation.
# 5. Calculate reactant concentration along the reactor.
# 6. Calculate percentage conversion.
# 7. Display results and generate graphs.
#
# REACTION MODEL:
# A -> B
#
# KINETICS:
# First-order reaction: rA = k * CA
# ============================================================


# ------------------------------------------------------------
# IMPORT REQUIRED MODULES
# ------------------------------------------------------------

import math
# Provides mathematical functions and constants.
# We use math.pi to calculate the reactor cross-sectional area.

import numpy as np
# NumPy is used for numerical calculations and handling arrays.

from scipy.integrate import solve_ivp
# solve_ivp is a numerical ODE solver from SciPy.
# It solves differential equations along the reactor length.

import matplotlib.pyplot as plt
# Matplotlib is used to create graphs and visualise results.


# ------------------------------------------------------------
# 1. REACTOR PARAMETERS
# ------------------------------------------------------------

reactor_length = 1.5
# Total reactor length [m]

reactor_diameter = 0.1
# Internal reactor diameter [m]

reactor_radius = reactor_diameter / 2
# Calculate reactor radius [m]

cross_sectional_area = math.pi * reactor_radius**2
# Calculate reactor cross-sectional area [m2]
# Formula: Ac = pi * radius^2


# ------------------------------------------------------------
# 2. OPERATING CONDITIONS
# ------------------------------------------------------------

inlet_pressure = 10e5
# Inlet pressure [Pa]
# 10e5 = 1,000,000 Pa = 10 bar

inlet_temperature = 500
# Inlet temperature [K]

gas_molar_flow = 0.1
# Total gas molar flow rate [mol/s]

gas_constant = 8.314
# Universal gas constant [J/(mol.K)]


# ------------------------------------------------------------
# 3. REACTANT AND PRODUCT INPUTS
# ------------------------------------------------------------

initial_mole_fraction_A = 0.50
# Initial fraction of reactant A in the gas mixture.
# 0.50 means 50% of the incoming gas is reactant A.

initial_mole_fraction_B = 0.0
# No product B is present at the reactor inlet.

initial_mole_fraction_inert = 0.50
# Remaining 50% is an inert gas.
# The inert gas does not participate in the reaction.


# Calculate the initial molar flow of each component.

FA0 = gas_molar_flow * initial_mole_fraction_A
# Initial molar flow of reactant A [mol/s].

FB0 = gas_molar_flow * initial_mole_fraction_B
# Initial molar flow of product B [mol/s].

Finert = gas_molar_flow * initial_mole_fraction_inert
# Molar flow of inert gas [mol/s].
# The inert gas remains constant because it does not react.


# ------------------------------------------------------------
# 4. REACTION KINETICS
# ------------------------------------------------------------

reaction_rate_constant = 0.02
# First-order reaction rate constant [1/s].
# This is a hypothetical value for our learning model.

# First-order reaction:
#
#             rA = k * CA
#
# rA = reaction rate [mol/(m3-bed.s)]
# k  = reaction rate constant [1/s]
# CA = reactant concentration [mol/m3]


# ------------------------------------------------------------
# 5. CALCULATE GAS VOLUMETRIC FLOW RATE
# ------------------------------------------------------------

volumetric_flow_rate = (
    gas_molar_flow * gas_constant * inlet_temperature
    / inlet_pressure
)

# Calculate gas volumetric flow rate using the ideal gas equation.
#
# Q = Ftotal * R * T / P
#
# Q = Volumetric flow rate [m3/s]
# Ftotal = Total molar flow rate [mol/s]
# R = Universal gas constant [J/(mol.K)]
# T = Temperature [K]
# P = Pressure [Pa]
#
# We assume constant pressure, temperature and total molar flow.
# Therefore, Q remains constant in this simplified model.


# ------------------------------------------------------------
# 6. CALCULATE INITIAL CONCENTRATIONS
# ------------------------------------------------------------

CA0 = FA0 / volumetric_flow_rate
# Initial concentration of reactant A [mol/m3].
# Formula: Concentration = Molar flow / Volumetric flow.

CB0 = FB0 / volumetric_flow_rate
# Initial concentration of product B [mol/m3].


# ------------------------------------------------------------
# 7. DEFINE THE REACTOR DIFFERENTIAL EQUATIONS
# ------------------------------------------------------------

def reactor_reaction_model(z, y):

    # This function calculates how reactant A and product B
    # change along the reactor length.

    # z = Position along the reactor [m].
    # y = List containing the current molar flow rates:
    #
    # y[0] = FA = Molar flow rate of reactant A [mol/s]
    # y[1] = FB = Molar flow rate of product B [mol/s]

    # --------------------------------------------------------
    # 7.1 EXTRACT CURRENT MOLAR FLOW RATES
    # --------------------------------------------------------

    FA = y[0] #First value
    # Current molar flow rate of reactant A.

    FB = y[1] # second value
    # Current molar flow rate of product B.


    # --------------------------------------------------------
    # 7.2 CALCULATE CURRENT CONCENTRATION OF REACTANT A
    # --------------------------------------------------------

    CA = FA / volumetric_flow_rate
    # Current concentration of A [mol/m3].
    # As A reacts, FA decreases and therefore CA decreases.


    # --------------------------------------------------------
    # 7.3 CALCULATE REACTION RATE
    # --------------------------------------------------------

    reaction_rate = reaction_rate_constant * CA

    # First-order reaction rate equation:
    #
    # rA = k * CA
    #
    # A higher concentration produces a higher reaction rate.


    # --------------------------------------------------------
    # 7.4 CALCULATE REACTANT CONSUMPTION
    # --------------------------------------------------------

    dFA_dz = -cross_sectional_area * reaction_rate

    # Reactant mass balance:
    #
    # dFA/dz = -Ac * rA
    #
    # Negative sign means reactant A is consumed.
    # The result describes how FA changes per metre of reactor.


    # --------------------------------------------------------
    # 7.5 CALCULATE PRODUCT FORMATION
    # --------------------------------------------------------

    dFB_dz = cross_sectional_area * reaction_rate

    # Product mass balance:
    #
    # dFB/dz = +Ac * rA
    #
    # Positive sign means product B is formed.
    # We assume 1 mole of A produces 1 mole of B.


    # --------------------------------------------------------
    # 7.6 RETURN DIFFERENTIAL EQUATIONS
    # --------------------------------------------------------

    return [dFA_dz, dFB_dz]

    # The function returns the rates of change of:
    # 1. Reactant A molar flow.
    # 2. Product B molar flow.
    #
    # SciPy uses these values to solve the equations
    # numerically along the reactor length.


# ------------------------------------------------------------
# 8. DEFINE AXIAL POSITIONS
# ------------------------------------------------------------

number_of_points = 6
# Number of positions at which we want results.

position_step = reactor_length / (number_of_points - 1)
# Calculate distance between consecutive positions.
#
# For example:
# 1.5 / (6 - 1) = 0.3 m

axial_positions = [
    i * position_step for i in range(number_of_points)
]

# This creates the positions:
# [0.0, 0.3, 0.6, 0.9, 1.2, 1.5] metres.
#
# These are the positions where we will display results.


# ------------------------------------------------------------
# 9. SOLVE THE REACTION DIFFERENTIAL EQUATIONS
# ------------------------------------------------------------

solution = solve_ivp(

    reactor_reaction_model,
    # Function containing our differential equations.

    [0, reactor_length],
    # Integration interval:
    # Start at reactor inlet (0 m).
    # Finish at reactor outlet (1.5 m).

    [FA0, FB0],
    # Initial conditions:
    # FA starts at FA0.
    # FB starts at FB0.

    t_eval=axial_positions
    # Ask SciPy to return results at our six axial positions.
)

# solve_ivp numerically calculates the changes in FA and FB
# between the reactor inlet and outlet.


# ------------------------------------------------------------
# 10. CHECK IF THE SOLUTION WAS SUCCESSFUL
# ------------------------------------------------------------

if not solution.success:

    raise RuntimeError("The reactor reaction calculation failed.")

# solution.success is True if SciPy completed successfully.
# If it failed, the program displays an error message.


# ------------------------------------------------------------
# 11. EXTRACT THE RESULTS
# ------------------------------------------------------------

FA_values = solution.y[0]
# Extract reactant A molar flow at each axial position.
# solution.y[0] represents the first state variable (FA).

FB_values = solution.y[1]
# Extract product B molar flow at each axial position.
# solution.y[1] represents the second state variable (FB).


# ------------------------------------------------------------
# 12. CALCULATE CONCENTRATION PROFILES
# ------------------------------------------------------------

CA_values = FA_values / volumetric_flow_rate
# Calculate reactant A concentration at every position.
# Unit: mol/m3.

CB_values = FB_values / volumetric_flow_rate
# Calculate product B concentration at every position.
# Unit: mol/m3.


# ------------------------------------------------------------
# 13. CALCULATE REACTION RATE AT EACH POSITION
# ------------------------------------------------------------

reaction_rate_values = reaction_rate_constant * CA_values

# Calculate reaction rate at each axial position.
# As CA decreases, reaction rate also decreases.
# Unit: mol/(m3-bed.s)


# ------------------------------------------------------------
# 14. CALCULATE REACTANT CONVERSION
# ------------------------------------------------------------

conversion_values = ((FA0 - FA_values) / FA0) * 100

# Conversion equation:
#
# X = ((FA0 - FA) / FA0) * 100
#
# FA0 = Initial reactant A flow.
# FA = Remaining reactant A flow.
#
# Multiplication by 100 converts the fraction into percentage.


# ------------------------------------------------------------
# 15. DISPLAY RESULTS
# ------------------------------------------------------------

print("\n======================================================")
print("       PACKED-BED REACTOR: REACTION RESULTS")
print("======================================================")

print("\nInitial Conditions:")
print(f"Total gas molar flow     : {gas_molar_flow:.4f} mol/s")
print(f"Initial A molar flow     : {FA0:.4f} mol/s")
print(f"Initial B molar flow     : {FB0:.4f} mol/s")
print(f"Inert gas molar flow     : {Finert:.4f} mol/s")
print(f"Volumetric flow rate     : {volumetric_flow_rate:.6f} m3/s")
print(f"Initial A concentration  : {CA0:.3f} mol/m3")
print(f"Reaction rate constant   : {reaction_rate_constant:.3f} 1/s")


# Display the calculated values in a table.

print("\n======================================================")
print("       REACTOR AXIAL REACTION PROFILE")
print("======================================================")

print(
    f"{'Position':>10} "
    f"{'FA':>12} "
    f"{'FB':>12} "
    f"{'CA':>12} "
    f"{'CB':>12} "
    f"{'Conversion':>13}"
)

print("-" * 75)

# zip() combines corresponding values from different lists.
# Each row displays results at the same axial position.

for z, FA, FB, CA, CB, X in zip(
    solution.t,
    FA_values,
    FB_values,
    CA_values,
    CB_values,
    conversion_values
):

    print(
        f"{z:10.2f} "
        f"{FA:12.5f} "
        f"{FB:12.5f} "
        f"{CA:12.3f} "
        f"{CB:12.3f} "
        f"{X:12.2f}%"
    )


# ------------------------------------------------------------
# 16. DISPLAY OUTLET RESULTS
# ------------------------------------------------------------

print("\n======================================================")
print("                 REACTOR OUTLET")
print("======================================================")

print(f"Outlet A flow rate      : {FA_values[-1]:.5f} mol/s")
print(f"Outlet B flow rate      : {FB_values[-1]:.5f} mol/s")

print(f"Outlet A concentration  : {CA_values[-1]:.3f} mol/m3")
print(f"Outlet B concentration  : {CB_values[-1]:.3f} mol/m3")

print(f"Final A conversion      : {conversion_values[-1]:.2f}%")

print("======================================================")


# ------------------------------------------------------------
# 17. GRAPH 1: REACTANT AND PRODUCT CONCENTRATION
# ------------------------------------------------------------

plt.figure(figsize=(9, 5))
# Create a new graph with width 9 inches and height 5 inches.

plt.plot(
    solution.t,
    CA_values,
    marker="o",
    label="Reactant A"
)
# Plot concentration of A along the reactor.

plt.plot(
    solution.t,
    CB_values,
    marker="s",
    label="Product B"
)
# Plot concentration of B along the reactor.

plt.xlabel("Reactor Length, z [m]")
# Label the horizontal axis.

plt.ylabel("Concentration [mol/m3]")
# Label the vertical axis.

plt.title("Reactant and Product Concentration Profiles")
# Give the graph a title.

plt.legend()
# Display labels identifying the two lines.

plt.grid(True)
# Add grid lines to make values easier to read.

plt.tight_layout()
# Adjust spacing so labels are not cut off.

plt.show()
# Display the graph.


# ------------------------------------------------------------
# 18. GRAPH 2: REACTANT CONVERSION
# ------------------------------------------------------------

plt.figure(figsize=(9, 5))
# Create another independent graph.

plt.plot(
    solution.t,
    conversion_values,
    marker="o"
)
# Plot percentage conversion along the reactor.

plt.xlabel("Reactor Length, z [m]")
# Horizontal axis: reactor position.

plt.ylabel("Reactant A Conversion [%]")
# Vertical axis: conversion percentage.

plt.title("Reactant Conversion Along the Reactor")
# Graph title.

plt.grid(True)
# Display grid lines.

plt.tight_layout()
# Adjust graph layout.

plt.show()
# Display the conversion graph.


# ------------------------------------------------------------
# 19. TASK COMPLETION
# ------------------------------------------------------------

print("\n======================================================")
print("              TASK 4 COMPLETED")
print("======================================================")

# The program has now:
# 1. Defined a first-order reaction A -> B.
# 2. Calculated the reaction rate.
# 3. Calculated reactant A consumption.
# 4. Calculated product B formation.
# 5. Calculated reactant concentration.
# 6. Calculated conversion percentage.
# 7. Displayed results in a table.
# 8. Generated concentration and conversion graphs.
