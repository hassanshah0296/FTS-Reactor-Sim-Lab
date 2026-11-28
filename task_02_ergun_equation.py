# ============================================================
# PROJECT: Web-Based Packed-Bed Reactor Simulation
# TASK 02: Pressure Drop Calculation Using Ergun Equation
# ============================================================

# ------------------------------------------------------------
# 1. REACTOR PARAMETERS
# ------------------------------------------------------------

reactor_length = 1.5          # Reactor length [m]
reactor_diameter = 0.1        # Reactor diameter [m]
particle_diameter = 0.003     # Particle diameter [m]
bed_porosity = 0.40           # Bed void fraction [-]


# ------------------------------------------------------------
# 2. GAS PROPERTIES
# ------------------------------------------------------------

gas_density = 1.2             # Gas density [kg/m3]
gas_viscosity = 1.81e-5       # Dynamic viscosity [Pa.s]


# ------------------------------------------------------------
# 3. FLOW CONDITIONS
# ------------------------------------------------------------

superficial_velocity = 0.5    # Superficial gas velocity [m/s]

# ------------------------------------------------------------
# 4. VISCOUS PRESSURE DROP
# ------------------------------------------------------------

viscous_pressure_gradient = (
    150 * gas_viscosity * (1 - bed_porosity)**2
    / (bed_porosity**3 * particle_diameter**2)
    * superficial_velocity
)


# ------------------------------------------------------------
# 5. INERTIAL PRESSURE DROP
# ------------------------------------------------------------

inertial_pressure_gradient = (
    1.75 * gas_density * (1 - bed_porosity)
    / (bed_porosity**3 * particle_diameter) #** square power
    * superficial_velocity**2
)

# ------------------------------------------------------------
# 6. TOTAL PRESSURE DROP
# ------------------------------------------------------------

total_pressure_gradient = (
    viscous_pressure_gradient
    + inertial_pressure_gradient
)

total_pressure_drop = total_pressure_gradient * reactor_length

# ------------------------------------------------------------
# 7. DISPLAY RESULTS
# ------------------------------------------------------------

print("\n========================================")
print(" PACKED BED REACTOR - TASK 02")
print(" PRESSURE DROP CALCULATION")
print("========================================")

print("\nInput Parameters:") #\n next line
print("------------------------------")

print(f"Reactor Length:        {reactor_length} m")
print(f"Particle Diameter:     {particle_diameter} m")
print(f"Bed Porosity:          {bed_porosity}")
print(f"Gas Density:           {gas_density} kg/m3")
print(f"Gas Viscosity:         {gas_viscosity} Pa.s")
print(f"Superficial Velocity:  {superficial_velocity} m/s")

print("\nPressure Drop Results:")
print("------------------------------")

print(f"Viscous Contribution:  {viscous_pressure_gradient:.2f} Pa/m") # f-strings print(f"Text {variable}") → formatted output with more control.
print(f"Inertial Contribution: {inertial_pressure_gradient:.2f} Pa/m")
print(f"Total Pressure Gradient: {total_pressure_gradient:.2f} Pa/m")

print(f"\nTotal Pressure Drop:   {total_pressure_drop:.2f} Pa")
print(f"Total Pressure Drop:   {total_pressure_drop / 1000:.4f} kPa")

print("========================================")