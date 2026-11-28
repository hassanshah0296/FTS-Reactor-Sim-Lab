
# ============================================================
# PROJECT: Web-Based Packed-Bed Reactor Simulation
# TASK 03: Pressure Distribution Along the Reactor
# ============================================================


# ------------------------------------------------------------
# 1. IMPORT LIBRARIES
# ------------------------------------------------------------

import matplotlib.pyplot as plt
# import = loads a Python library
# matplotlib.pyplot = library module used for plotting graphs
# as plt = gives the library a shorter name


# ------------------------------------------------------------
# 2. REACTOR PARAMETERS
# ------------------------------------------------------------

reactor_length = 1.5          # Reactor length [m]
reactor_diameter = 0.1        # Reactor diameter [m]
particle_diameter = 0.003     # Particle diameter [m]
bed_porosity = 0.40           # Bed void fraction [-]


# ------------------------------------------------------------
# 3. GAS PROPERTIES AND FLOW CONDITIONS
# ------------------------------------------------------------

gas_density = 1.2             # Gas density [kg/m3]
gas_viscosity = 1.81e-5       # Dynamic viscosity [Pa.s]

superficial_velocity = 0.5    # Superficial gas velocity [m/s]

inlet_pressure = 500000       # Inlet pressure [Pa] (5 bar)


# ------------------------------------------------------------
# 4. CALCULATE PRESSURE DROP USING ERGUN EQUATION
# ------------------------------------------------------------

# Calculate viscous pressure contribution [Pa/m]
# ** means power (e.g. x**2 means x squared)

viscous_pressure_gradient = (
    150 * gas_viscosity * (1 - bed_porosity)**2
    / (bed_porosity**3 * particle_diameter**2)
    * superficial_velocity
)


# Calculate inertial pressure contribution [Pa/m]

inertial_pressure_gradient = (
    1.75 * gas_density * (1 - bed_porosity)
    / (bed_porosity**3 * particle_diameter)
    * superficial_velocity**2
)


# Add both contributions to get total pressure gradient [Pa/m]

total_pressure_gradient = (
    viscous_pressure_gradient
    + inertial_pressure_gradient
)


# Calculate total pressure drop across the reactor [Pa]
# Pressure gradient [Pa/m] multiplied by length [m]

total_pressure_drop = total_pressure_gradient * reactor_length


# ------------------------------------------------------------
# 5. GENERATE AXIAL POSITIONS ALONG THE REACTOR
# ------------------------------------------------------------

number_of_points = 6
# We want to calculate pressure at six positions

position_step = reactor_length / (number_of_points - 1)
# Calculates distance between consecutive points

axial_positions = []
# Creates an empty list to store axial positions


for i in range(number_of_points):
    # for = repeats the instructions
    # range(6) generates 0, 1, 2, 3, 4, 5
    # i = current loop number

    z = i * position_step
    # Calculates current axial position
    # Example: i = 3, z = 3 * 0.3 = 0.9 m

    axial_positions.append(z)
    # append() adds the calculated position to the list


# ------------------------------------------------------------
# 6. CALCULATE PRESSURE AT EACH AXIAL POSITION
# ------------------------------------------------------------

pressure_values = []
# Creates an empty list to store calculated pressures


for z in axial_positions:
    # Takes each axial position from the list, one by one

    pressure = inlet_pressure - total_pressure_gradient * z
    # Calculates pressure using the linear pressure equation
    # P(z) = Pin - (pressure gradient * axial position)

    pressure_values.append(pressure)
    # Stores the calculated pressure in the pressure list


# ------------------------------------------------------------
# 7. DISPLAY PRESSURE DISTRIBUTION
# ------------------------------------------------------------

print("\n==============================================")
print(" PACKED BED REACTOR - TASK 03")
print(" PRESSURE DISTRIBUTION")
print("==============================================")

# \n creates a new line
# f-string allows variables to be inserted inside text
# :.2f displays a number with two decimal places

print(f"\nInlet Pressure: {inlet_pressure / 100000:.4f} bar")
print(f"Total Pressure Drop: {total_pressure_drop:.2f} Pa")


print("\nPressure Distribution Table")
print("----------------------------------------------")


# Print column headings
# :<20 aligns text to the left in a 20-character space

print(f"{'Position [m]':<20} {'Pressure [Pa]':<20} {'Pressure [bar]'}")


# zip() combines corresponding values from two lists
# First list = axial positions
# Second list = calculated pressures

for z, pressure in zip(axial_positions, pressure_values):

    print(f"{z:<20.2f} {pressure:<20.2f} {pressure / 100000:.5f}") # Display z with 2 decimal places, left-aligned in a field 20 characters wide.


print("----------------------------------------------")


# [-1] selects the last element of the pressure list
# The last pressure represents the reactor outlet pressure

print(f"Outlet Pressure: {pressure_values[-1] / 100000:.5f} bar")

print("==============================================")


# ------------------------------------------------------------
# 8. PREPARE PRESSURE VALUES FOR GRAPH
# ------------------------------------------------------------

# Convert all pressure values from Pa to bar
# p represents each pressure value in the list
# This is called a list comprehension

#list comprehension
pressure_values_bar = [p / 100000 for p in pressure_values] # for p in pressure_values: takes each pressure value one by one
# pressure_values_bar: stores the converted values in a new list.

# ------------------------------------------------------------
# 9. PLOT PRESSURE DISTRIBUTION
# ------------------------------------------------------------

# Create a graph with width = 8 inches and height = 5 inches

plt.figure(figsize=(8, 5))


# Plot pressure against axial position

plt.plot(
    axial_positions,          # X-axis: Reactor length [m]
    pressure_values_bar,      # Y-axis: Pressure [bar]
    marker="o",               # Circular markers at each point
    linestyle="-",            # Solid line connecting points
    label="Pressure Profile"  # Name of the plotted line
)


# Add axis labels

plt.xlabel("Reactor Length [m]")    # Horizontal axis
plt.ylabel("Pressure [bar]")       # Vertical axis


# Add graph title

plt.title("Pressure Distribution Along Packed Bed Reactor")


# Display grid lines

plt.grid(True)


# Display legend

plt.legend()


# Adjust graph spacing

plt.tight_layout()


# Display the final graph

plt.show()
