"""
Project 6: Ballast Optimization | Mass Distribution

Datum: front axle = 0 mm.
Positions increase rearward from the front axle.
A negative position means the component centroid is ahead of the front axle.

The driver and power-unit masses use published regulatory minimum values.
All other component masses and all component positions are transparent
lumped-mass modelling assumptions, not data from a specific team.
"""
import csv
from pathlib import Path
import matplotlib.pyplot as plt

TARGET_TOTAL_MASS_KG = 798.0
WHEELBASE_MM = 3600.0

# Each entry is:
# (component name, mass in kg, longitudinal position in mm from front axle)
fixed_components = [
    ("Front wing and nose", 25.0, -400.0),
    ("Front wheels, tyres, brakes and suspension", 70.0, 0.0),
    ("Chassis, monocoque and halo", 85.0, 1450.0),
    ("Driver, seat and kit", 80.0, 1650.0),
    ("Cooling system, sidepods and fluids", 55.0, 2050.0),
    ("Empty fuel tank and fuel system", 25.0, 1950.0),
    ("Power unit", 151.0, 2650.0),
    ("Gearbox, drivetrain and rear crash structure", 55.0, 3250.0),
    ("Rear wheels, tyres, brakes and suspension", 80.0, 3600.0),
    ("Floor, bodywork and rear wing", 70.0, 2100.0),
    ("Electronics, hydraulics, steering and miscellaneous systems", 54.0, 1700.0),
]

fixed_mass_kg = sum(mass_kg for _, mass_kg, _ in fixed_components)
ballast_mass_kg = TARGET_TOTAL_MASS_KG - fixed_mass_kg
total_mass_kg = fixed_mass_kg + ballast_mass_kg

print("Fixed components:")
for component_name, mass_kg, position_mm in fixed_components:
    print(f"{component_name}: {mass_kg:.1f} kg at {position_mm:.0f} mm")

print(f"\nFixed mass: {fixed_mass_kg:.1f} kg")
print(f"Ballast mass: {ballast_mass_kg:.1f} kg")
print(f"Total mass: {total_mass_kg:.1f} kg")

assert ballast_mass_kg > 0, "Ballast mass must be positive."
assert abs(total_mass_kg - TARGET_TOTAL_MASS_KG) < 1e-9

print("Mass checks passed.")


fixed_moment_kg_mm = sum(
    mass_kg * position_mm
    for _, mass_kg, position_mm in fixed_components
)


def calculate_balance(ballast_position_mm):
    total_moment_kg_mm = (
        fixed_moment_kg_mm + ballast_mass_kg * ballast_position_mm
    )
    cog_position_mm = total_moment_kg_mm / TARGET_TOTAL_MASS_KG
    front_axle_load_percent = (
        (WHEELBASE_MM - cog_position_mm) / WHEELBASE_MM * 100.0
    )
    rear_axle_load_percent = 100.0 - front_axle_load_percent

    return cog_position_mm, front_axle_load_percent, rear_axle_load_percent


first_guess_ballast_position_mm = 1800.0
first_guess_cog_mm, first_guess_front_percent, first_guess_rear_percent = (
    calculate_balance(first_guess_ballast_position_mm)
)

print("\nFirst-guess ballast position:")
print(f"Ballast position: {first_guess_ballast_position_mm:.0f} mm")
print(f"Centre of gravity position: {first_guess_cog_mm:.1f} mm")
print(f"Front axle load: {first_guess_front_percent:.2f}%")
print(f"Rear axle load: {first_guess_rear_percent:.2f}%")

# Direction check: moving the same ballast forward must increase front load.
forward_test_position_mm = 1200.0
_, forward_test_front_percent, _ = calculate_balance(
    forward_test_position_mm
)

print("\nDirection check:")
print(
    f"Front axle load at {forward_test_position_mm:.0f} mm: "
    f"{forward_test_front_percent:.2f}%"
)

assert forward_test_front_percent > first_guess_front_percent
assert abs(first_guess_front_percent + first_guess_rear_percent - 100.0) < 1e-9

print("Direction and percentage checks passed.")


def solve_ballast_position(target_front_axle_load_percent):
    target_front_fraction = target_front_axle_load_percent / 100.0
    required_cog_position_mm = WHEELBASE_MM * (1.0 - target_front_fraction)
    required_total_moment_kg_mm = (
        TARGET_TOTAL_MASS_KG * required_cog_position_mm
    )
    ballast_position_mm = (
        required_total_moment_kg_mm - fixed_moment_kg_mm
    ) / ballast_mass_kg

    return ballast_position_mm


target_cases = [
    ("Rear-biased edge", 44.5),
    ("Mid-window", 45.25),
    ("Front-biased edge", 46.0),
]

solved_cases = []

print("\nSolved ballast positions:")

for case_name, target_front_percent in target_cases:
    ballast_position_mm = solve_ballast_position(target_front_percent)

    check_cog_mm, check_front_percent, check_rear_percent = calculate_balance(
        ballast_position_mm
    )

    assert abs(check_front_percent - target_front_percent) < 1e-9
    assert abs(check_front_percent + check_rear_percent - 100.0) < 1e-9

    solved_cases.append(
        (
            case_name,
            target_front_percent,
            check_rear_percent,
            check_cog_mm,
            ballast_position_mm,
        )
    )

    print(
        f"{case_name}: target {target_front_percent:.2f}% front, "
        f"ballast at {ballast_position_mm:.1f} mm, "
        f"CoG at {check_cog_mm:.1f} mm, "
        f"verified front load {check_front_percent:.2f}%"
    )

rear_biased_ballast_position_mm = solved_cases[0][4]
mid_window_ballast_position_mm = solved_cases[1][4]
front_biased_ballast_position_mm = solved_cases[2][4]

assert (
    rear_biased_ballast_position_mm
    > mid_window_ballast_position_mm
    > front_biased_ballast_position_mm
)

allowable_ballast_range_mm = (
    rear_biased_ballast_position_mm - front_biased_ballast_position_mm
)

print(
    "\nAllowable ballast position range: "
    f"{front_biased_ballast_position_mm:.1f} mm to "
    f"{rear_biased_ballast_position_mm:.1f} mm from the front axle"
)
print(f"Width of allowable range: {allowable_ballast_range_mm:.1f} mm")
print("Solved-position verification checks passed.")


results_directory = Path("results")
results_directory.mkdir(exist_ok=True)

table_path = results_directory / "table-three-cases.csv"

table_rows = []

for (
    case_name,
    front_percent,
    rear_percent,
    cog_position_mm,
    ballast_position_mm,
) in solved_cases:
    front_axle_load_kg = TARGET_TOTAL_MASS_KG * front_percent / 100.0
    rear_axle_load_kg = TARGET_TOTAL_MASS_KG * rear_percent / 100.0

    assert abs(front_percent + rear_percent - 100.0) < 1e-9
    assert abs(
        front_axle_load_kg + rear_axle_load_kg - TARGET_TOTAL_MASS_KG
    ) < 1e-9

    table_rows.append(
        {
            "case": case_name,
            "front_axle_load_percent": f"{front_percent:.2f}",
            "rear_axle_load_percent": f"{rear_percent:.2f}",
            "front_axle_load_kg": f"{front_axle_load_kg:.2f}",
            "rear_axle_load_kg": f"{rear_axle_load_kg:.2f}",
            "cog_position_mm_from_front_axle": f"{cog_position_mm:.1f}",
            "ballast_position_mm_from_front_axle": (
                f"{ballast_position_mm:.1f}"
            ),
        }
    )

with table_path.open("w", newline="", encoding="utf-8") as table_file:
    writer = csv.DictWriter(
        table_file,
        fieldnames=[
            "case",
            "front_axle_load_percent",
            "rear_axle_load_percent",
            "front_axle_load_kg",
            "rear_axle_load_kg",
            "cog_position_mm_from_front_axle",
            "ballast_position_mm_from_front_axle",
        ],
    )
    writer.writeheader()
    writer.writerows(table_rows)

print(f"\nSaved {table_path}")
print("Three-case table checks passed.")


figure_path = results_directory / "figure-1-ballast-range.png"

fig, ax = plt.subplots(figsize=(10, 3.5))

# Show the full wheelbase as a baseline.
ax.plot([0, WHEELBASE_MM], [0.5, 0.5], color="black", linewidth=2)

# Shade the allowable ballast range.
ax.axvspan(
    front_biased_ballast_position_mm,
    rear_biased_ballast_position_mm,
    ymin=0.32,
    ymax=0.68,
    color="tab:blue",
    alpha=0.25,
    label="Allowable ballast range",
)

# Mark the axles.
ax.axvline(0, color="black", linewidth=1.5)
ax.axvline(WHEELBASE_MM, color="black", linewidth=1.5)
ax.text(40, 0.88, "Front axle\n0 mm", ha="left", va="center")
ax.text(
    WHEELBASE_MM - 40,
    0.88,
    f"Rear axle\n{WHEELBASE_MM:.0f} mm",
    ha="right",
    va="center",
)

case_plot_data = [
    (
        "Front-biased edge",
        46.0,
        front_biased_ballast_position_mm,
        0.78,
    ),
    (
        "Mid-window",
        45.25,
        mid_window_ballast_position_mm,
        0.18,
    ),
    (
        "Rear-biased edge",
        44.5,
        rear_biased_ballast_position_mm,
        0.78,
    ),
]

for case_name, front_percent, ballast_position_mm, label_y in case_plot_data:
    ax.scatter(
        [ballast_position_mm],
        [0.5],
        s=90,
        color="tab:blue",
        edgecolors="white",
        linewidths=1.2,
        zorder=5,
    )
    ax.annotate(
        f"{case_name}\n{front_percent:.2f}% front\n{ballast_position_mm:.1f} mm",
        xy=(ballast_position_mm, 0.5),
        xytext=(ballast_position_mm, label_y),
        ha="center",
        va="center",
        arrowprops={"arrowstyle": "-", "color": "tab:blue"},
    )

ax.set_xlim(-150, WHEELBASE_MM + 150)
ax.set_ylim(0, 1)
ax.set_yticks([])
ax.set_xlabel("Ballast position from front axle (mm)")
ax.set_title("Allowable ballast position range for 44.5% to 46.0% front axle load")
ax.grid(axis="x", alpha=0.25)
ax.legend(loc="lower right")

fig.tight_layout()
fig.savefig(figure_path, dpi=200, bbox_inches="tight")
plt.close(fig)

assert figure_path.exists()
assert figure_path.stat().st_size > 0

print(f"Saved {figure_path} ({figure_path.stat().st_size} bytes)")
print("Figure checks passed.")