"""Named inputs for Project 8: Ride Height vs. Plank Wear.

Every value that could change the result lives in this file.
Assumptions are labelled as assumptions, not presented as team data.
"""

# Baseline car carried forward from Projects 6 and 7.
CAR_MASS_KG = 798.0
WHEELBASE_MM = 3600.0
COG_BEHIND_FRONT_AXLE_MM = 1971.0
STATIC_FRONT_WEIGHT_SHARE = 0.4525
STATIC_REAR_WEIGHT_SHARE = 0.5475

# Standard sea-level air density.
AIR_DENSITY_KG_M3 = 1.225
GRAVITY_M_S2 = 9.81

# Aerodynamic assumptions.
# Reference area is the rounded frontal reference area.
REFERENCE_AREA_M2 = 1.50

# Positive magnitude. As a lift coefficient, this would be -4.00.
# Held constant across the sweep as a deliberate simplification.
DOWNFORCE_COEFFICIENT = 4.00

# Share of total downforce carried by each axle.
AERO_BALANCE_FRONT = 0.45
AERO_BALANCE_REAR = 0.55

# One representative static plank clearance for a heave-only model.
# This is measured with the car already sitting on its springs,
# so car weight is not added again in the deflection calculation.
STATIC_RIDE_HEIGHT_MM = 40.0

# Effective vertical stiffness at each corner, in N/mm.
# These illustrative cases bracket the contact threshold.
# The same stiffness is used at all four corners to isolate
# the effect of stiffness from front-to-rear setup differences.
SPRING_STIFFNESS_N_PER_MM = {
    "soft": 150,
    "medium": 250,
    "stiff": 350,
}

# Study definition.
HEADLINE_SPEED_KMH = 300
SPEEDS_KMH = (50, 100, 150, 200, 250, 300, 350)
PLANK_WEAR_LIMIT_MM = 1.0


if __name__ == "__main__":
    print("Project 8 inputs")
    print(f"Car mass: {CAR_MASS_KG:.1f} kg")
    print(f"Air density: {AIR_DENSITY_KG_M3:.3f} kg/m3")
    print(f"Reference area: {REFERENCE_AREA_M2:.2f} m2")
    print(f"Downforce coefficient: {DOWNFORCE_COEFFICIENT:.2f}")
    print(
        "Downforce area: "
        f"{DOWNFORCE_COEFFICIENT * REFERENCE_AREA_M2:.2f} m2"
    )
    print(
        "Aero balance check: "
        f"{AERO_BALANCE_FRONT + AERO_BALANCE_REAR:.2f}"
    )
    print(f"Static ride height: {STATIC_RIDE_HEIGHT_MM:.1f} mm")
    print(f"Spring stiffnesses: {SPRING_STIFFNESS_N_PER_MM}")
    print(f"Speed sweep: {SPEEDS_KMH} km/h")