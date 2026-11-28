
# ============================================================
# PROJECT: Python-Based Packed-Bed Reactor Simulation
# TASK 1: Define Reactor Input Parameters
#
# PURPOSE:
# Define the reactor geometry, catalyst properties, gas
# properties and operating conditions.
#
# Then calculate basic reactor dimensions and display
# an organized summary of all input parameters.
# ============================================================


# ------------------------------------------------------------
# IMPORT REQUIRED MODULES
# ------------------------------------------------------------

import math 
# math is a built-in Python module. It provides mathematical functions and constants.

# ------------------------------------------------------------
# 1. REACTOR GEOMETRY
# ------------------------------------------------------------

reactor_length = 1.5
# Total length of the packed-bed reactor.
# Unit: metre [m]

reactor_diameter = 0.1
# Internal diameter of the reactor.
# Unit: metre [m]


# ------------------------------------------------------------
# 2. PARTICLE AND BED PROPERTIES
# ------------------------------------------------------------

particle_diameter = 0.003
# Diameter of individual catalyst particles.
# Unit: metre [m]

bed_porosity = 0.40
# Fraction of the total bed volume occupied by empty spaces.
# 0.40 means 40% void space and 60% solid particles.


# ------------------------------------------------------------
# 3. GAS PROPERTIES
# ------------------------------------------------------------

gas_viscosity = 2.5e-5
# Dynamic viscosity of the gas.
# Unit: Pascal-second [Pa.s]


gas_molecular_weight = 0.028
# Unit: kilogram per mole [kg/mol]

# ------------------------------------------------------------
# 4. OPERATING CONDITIONS
# ------------------------------------------------------------

inlet_pressure = 10e5
# Unit: Pascal [Pa]
# 10 x 10^5 = 10 bar.

inlet_temperature = 500
# Unit: Kelvin [K]

gas_molar_flow = 0.1
# Unit: mole per second [mol/s]


# ------------------------------------------------------------
# 5. PHYSICAL CONSTANTS
# ------------------------------------------------------------

gas_constant = 8.314
# Universal gas constant.
# Unit: Joule per mole per Kelvin [J/(mol.K)]


# ------------------------------------------------------------
# 6. CALCULATE REACTOR GEOMETRY
# ------------------------------------------------------------

reactor_radius = reactor_diameter / 2
# Unit: metre [m]


cross_sectional_area = math.pi * reactor_radius**2
# Unit: square metre [m2]


reactor_volume = cross_sectional_area * reactor_length
# Unit: cubic metre [m3]


bed_volume = reactor_volume * (1 - bed_porosity)
# Calculate the volume occupied by solid particles.
# Formula: Solid volume = Total volume x (1 - porosity)
# Unit: cubic metre [m3]


void_volume = reactor_volume * bed_porosity
# This is the space available for gas to flow.
# Unit: cubic metre [m3]


# ------------------------------------------------------------
# 7. DISPLAY RESULTS
# ------------------------------------------------------------

# print() displays information in the terminal.
#
# \n creates a new line.
# For example, print("\nReactor Geometry:")
# moves the heading onto a new line.
#
# The f before a string allows us to insert variable values.
# Example: f"Length = {reactor_length}"
#
# Formatting:
# :.2f  = 2 digits after the decimal point.
# :.3f  = 3 digits after the decimal point.
# :.6f  = 6 digits after the decimal point.
# :.2e  = scientific notation with 2 decimal places.


print("\n================================================")
print("       PACKED-BED REACTOR INPUT SUMMARY")
print("================================================")


# ------------------------------------------------------------
# 7.1 DISPLAY REACTOR GEOMETRY
# ------------------------------------------------------------

print("\n1. REACTOR GEOMETRY")
# Display a heading for reactor dimensions.

print(f"Reactor length       : {reactor_length:.3f} m")
# Display reactor length with 3 decimal places.

print(f"Reactor diameter     : {reactor_diameter:.3f} m")
# Display reactor diameter with 3 decimal places.

print(f"Reactor radius       : {reactor_radius:.3f} m")
# Display calculated reactor radius.

print(f"Cross-sectional area : {cross_sectional_area:.6f} m2")

print(f"Total reactor volume : {reactor_volume:.6f} m3")

# ------------------------------------------------------------
# 7.2 DISPLAY PARTICLE AND BED PROPERTIES
# ------------------------------------------------------------

print("\n2. PARTICLE AND BED PROPERTIES")

print(f"Particle diameter    : {particle_diameter:.4f} m")

print(f"Bed porosity         : {bed_porosity:.2f}")

print(f"Solid bed volume     : {bed_volume:.6f} m3")

print(f"Void volume          : {void_volume:.6f} m3")

# ------------------------------------------------------------
# 7.3 DISPLAY OPERATING CONDITIONS
# ------------------------------------------------------------

print("\n3. OPERATING CONDITIONS")

# Display a heading for reactor operating conditions.

print(f"Inlet pressure       : {inlet_pressure / 1e5:.2f} bar")


print(f"Inlet temperature    : {inlet_temperature:.2f} K")


print(f"Gas molar flow       : {gas_molar_flow:.3f} mol/s")



# ------------------------------------------------------------
# 7.4 DISPLAY GAS PROPERTIES
# ------------------------------------------------------------

print("\n4. GAS PROPERTIES")

print(f"Gas viscosity        : {gas_viscosity:.2e} Pa.s")
# :.2e is useful because viscosity is a very small number.
# Example: 2.50e-05 = 0.000025.

print(f"Molecular weight     : {gas_molecular_weight:.3f} kg/mol")



# ------------------------------------------------------------
# 7.5 TASK COMPLETION MESSAGE
# ------------------------------------------------------------

print("\n================================================")
print("             TASK 1 COMPLETED")
print("================================================")

# The program has now:
# 1. Defined reactor input parameters.
# 2. Calculated the reactor radius.
# 3. Calculated cross-sectional area.
# 4. Calculated total reactor volume.
# 5. Calculated solid and void volumes.
# 6. Displayed all input parameters and calculated values.
