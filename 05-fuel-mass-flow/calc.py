"""Project 5: Fuel Mass Flow | Powertrain Thermodynamics.

Question:
If fuel mass flow is limited to 100 kg/h, how much theoretical power
can be produced, and how does thermal efficiency affect that power?
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# Assumptions
# -----------
# 1. The maximum fuel mass flow is 100 kg/h.
# 2. The fuel is represented by typical racing gasoline with a lower
#    heating value (LHV) of 43.5 MJ/kg.
# 3. LHV source: John Coxon, "Home Grown Power", Autoindustry/EEMS.
#    http://eemsonline.co.uk/articles/23-08-06
# 4. The exact composition and LHV of a Formula 1 fuel blend are not
#    assumed to be known, so the racing-gasoline value is representative.
# 5. Fuel flow is steady and operating at the stated limit.
# 6. This is a theoretical energy-conversion calculation. Thermal
#    efficiency will represent the fraction of fuel energy converted
#    into useful power.

FUEL_FLOW_LIMIT_KG_PER_H = 100.0
FUEL_LHV_MJ_PER_KG = 43.5

# Convert the fuel mass flow from kg/h to kg/s.
# There are 3600 seconds in one hour.
fuel_flow_kg_per_s = FUEL_FLOW_LIMIT_KG_PER_H / 3600

# Convert kg/s to g/s.
# There are 1000 grams in one kilogram.
fuel_flow_g_per_s = fuel_flow_kg_per_s * 1000

# Reverse-check the conversion by converting kg/s back to kg/h.
reverse_check_kg_per_h = fuel_flow_kg_per_s * 3600

if abs(reverse_check_kg_per_h - FUEL_FLOW_LIMIT_KG_PER_H) > 1e-9:
    raise ValueError("Fuel-flow conversion failed the reverse check.")

print(f"Fuel flow limit: {FUEL_FLOW_LIMIT_KG_PER_H:.2f} kg/h")
print(f"Fuel flow: {fuel_flow_kg_per_s:.5f} kg/s")
print(f"Fuel flow: {fuel_flow_g_per_s:.2f} g/s")
print(f"Reverse check: {reverse_check_kg_per_h:.2f} kg/h")
print("Reverse check passed.")

# Calculate the theoretical thermal power supplied by the fuel.
#
# fuel_flow_kg_per_s has units of kg/s.
# FUEL_LHV_MJ_PER_KG has units of MJ/kg.
# Multiplying them cancels kg and leaves MJ/s.
# Because 1 MW = 1 MJ/s, the result is thermal power in MW.
thermal_power_mw = fuel_flow_kg_per_s * FUEL_LHV_MJ_PER_KG

# Convert MW to kW.
thermal_power_kw = thermal_power_mw * 1000

# Arithmetic check: calculate kW directly from kg/s and MJ/kg.
# The extra factor of 1000 converts MJ/s into kJ/s, which is kW.
thermal_power_kw_check = (
    fuel_flow_kg_per_s * FUEL_LHV_MJ_PER_KG * 1000
)

if abs(thermal_power_kw - thermal_power_kw_check) > 1e-9:
    raise ValueError("Thermal-power calculation failed its check.")

print(f"Theoretical fuel thermal power: {thermal_power_mw:.3f} MW")
print(f"Theoretical fuel thermal power: {thermal_power_kw:.1f} kW")
print("Thermal-power check passed.")

# Calculate theoretical useful power at 45% thermal efficiency.
EFFICIENCY_45_PERCENT = 0.45
KW_TO_HP = 1.341

useful_power_45_kw = thermal_power_kw * EFFICIENCY_45_PERCENT
useful_power_45_hp = useful_power_45_kw * KW_TO_HP

# Check that useful power really is 45% of thermal power.
efficiency_45_check = useful_power_45_kw / thermal_power_kw

if abs(efficiency_45_check - EFFICIENCY_45_PERCENT) > 1e-9:
    raise ValueError("45% efficiency calculation failed its check.")

# Check the kW-to-hp conversion.
hp_conversion_check = useful_power_45_hp / useful_power_45_kw

if abs(hp_conversion_check - KW_TO_HP) > 1e-9:
    raise ValueError("Horsepower conversion failed its check.")

print(
    "Theoretical useful power at 45% efficiency: "
    f"{useful_power_45_kw:.1f} kW"
)
print(
    "Theoretical useful power at 45% efficiency: "
    f"{useful_power_45_hp:.1f} hp"
)
print("45% efficiency checks passed.")

# Calculate theoretical useful power at 50% thermal efficiency.
EFFICIENCY_50_PERCENT = 0.50

useful_power_50_kw = thermal_power_kw * EFFICIENCY_50_PERCENT
useful_power_50_hp = useful_power_50_kw * KW_TO_HP

# Calculate the additional useful power gained by moving
# from 45% to 50% efficiency at the same fuel flow.
additional_power_kw = useful_power_50_kw - useful_power_45_kw
additional_power_hp = useful_power_50_hp - useful_power_45_hp

# Calculate the relative percentage gain in useful power.
# The 45% case is the reference value, so it is the denominator.
percentage_power_gain = (
    additional_power_kw / useful_power_45_kw
) * 100

# Check that useful power really is 50% of thermal power.
efficiency_50_check = useful_power_50_kw / thermal_power_kw

if abs(efficiency_50_check - EFFICIENCY_50_PERCENT) > 1e-9:
    raise ValueError("50% efficiency calculation failed its check.")

# Because thermal power is unchanged, useful power should scale
# directly with efficiency: P50 = P45 x 50/45.
ratio_check_kw = useful_power_45_kw * (50 / 45)

if abs(useful_power_50_kw - ratio_check_kw) > 1e-9:
    raise ValueError("Efficiency ratio check failed.")

# Check that the 45% power plus the gain returns the 50% power.
if abs(
    (useful_power_45_kw + additional_power_kw)
    - useful_power_50_kw
) > 1e-9:
    raise ValueError("Additional-power check failed.")

print(
    "Theoretical useful power at 50% efficiency: "
    f"{useful_power_50_kw:.1f} kW"
)
print(
    "Theoretical useful power at 50% efficiency: "
    f"{useful_power_50_hp:.1f} hp"
)
print(f"Additional useful power: {additional_power_kw:.1f} kW")
print(f"Additional useful power: {additional_power_hp:.1f} hp")
print(f"Relative useful-power gain: {percentage_power_gain:.2f}%")
print("50% efficiency checks passed.")

# Sweep thermal efficiency from 40% to 55% in 1% steps.
efficiency_percent_values = list(range(40, 56))
efficiency_fraction_values = [
    efficiency_percent / 100
    for efficiency_percent in efficiency_percent_values
]

useful_power_sweep_kw = [
    thermal_power_kw * efficiency_fraction
    for efficiency_fraction in efficiency_fraction_values
]

useful_power_sweep_hp = [
    useful_power_kw * KW_TO_HP
    for useful_power_kw in useful_power_sweep_kw
]

sweep_table = pd.DataFrame(
    {
        "efficiency_percent": efficiency_percent_values,
        "efficiency_fraction": efficiency_fraction_values,
        "fuel_flow_kg_per_h": FUEL_FLOW_LIMIT_KG_PER_H,
        "fuel_lhv_mj_per_kg": FUEL_LHV_MJ_PER_KG,
        "thermal_power_kw": thermal_power_kw,
        "useful_power_kw": useful_power_sweep_kw,
        "useful_power_hp": useful_power_sweep_hp,
    }
)

# Check that the sweep contains 40% through 55% inclusive.
if len(sweep_table) != 16:
    raise ValueError("Efficiency sweep should contain 16 rows.")

if sweep_table["efficiency_percent"].iloc[0] != 40:
    raise ValueError("Efficiency sweep should start at 40%.")

if sweep_table["efficiency_percent"].iloc[-1] != 55:
    raise ValueError("Efficiency sweep should end at 55%.")

# Check that useful power increases at every step.
power_steps_kw = [
    useful_power_sweep_kw[index + 1] - useful_power_sweep_kw[index]
    for index in range(len(useful_power_sweep_kw) - 1)
]

if any(power_step <= 0 for power_step in power_steps_kw):
    raise ValueError("Useful power should increase with efficiency.")

# Equal power steps confirm the straight-line relationship.
if max(power_steps_kw) - min(power_steps_kw) > 1e-9:
    raise ValueError("Efficiency sweep is not linear.")

# Check the sweep against the separately calculated 45% and 50% cases.
sweep_power_45_kw = sweep_table.loc[
    sweep_table["efficiency_percent"] == 45,
    "useful_power_kw",
].iloc[0]

sweep_power_50_kw = sweep_table.loc[
    sweep_table["efficiency_percent"] == 50,
    "useful_power_kw",
].iloc[0]

if abs(sweep_power_45_kw - useful_power_45_kw) > 1e-9:
    raise ValueError("Sweep does not match the 45% calculation.")

if abs(sweep_power_50_kw - useful_power_50_kw) > 1e-9:
    raise ValueError("Sweep does not match the 50% calculation.")

# Create the results folder if it does not already exist.
project_folder = Path(__file__).resolve().parent
results_folder = project_folder / "results"
results_folder.mkdir(parents=True, exist_ok=True)

# Save a rounded copy of the table for reading and publication.
table_path = results_folder / "table-efficiency-sweep.csv"

sweep_table_rounded = sweep_table.round(
    {
        "efficiency_fraction": 2,
        "fuel_flow_kg_per_h": 1,
        "fuel_lhv_mj_per_kg": 1,
        "thermal_power_kw": 1,
        "useful_power_kw": 1,
        "useful_power_hp": 1,
    }
)

sweep_table_rounded.to_csv(table_path, index=False)

# Plot theoretical useful power against thermal efficiency.
figure_path = (
    results_folder / "figure-1-power-vs-efficiency.png"
)

plt.figure(figsize=(9, 5.5))
plt.plot(
    efficiency_percent_values,
    useful_power_sweep_kw,
    marker="o",
    linewidth=2,
)

# Highlight the two efficiency cases calculated earlier.
for highlighted_efficiency in (45, 50):
    highlighted_power_kw = (
        thermal_power_kw * highlighted_efficiency / 100
    )
    plt.scatter(
        [highlighted_efficiency],
        [highlighted_power_kw],
        s=90,
        zorder=3,
    )
    plt.annotate(
        f"{highlighted_efficiency}%",
        (highlighted_efficiency, highlighted_power_kw),
        textcoords="offset points",
        xytext=(0, 10),
        ha="center",
    )

plt.title("Theoretical Useful Power vs Thermal Efficiency")
plt.xlabel("Thermal efficiency (%)")
plt.ylabel("Theoretical useful power (kW)")
plt.xticks(efficiency_percent_values)
plt.ylim(0, max(useful_power_sweep_kw) * 1.08)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(figure_path, dpi=300, bbox_inches="tight")
plt.close()

if not table_path.exists() or table_path.stat().st_size == 0:
    raise ValueError("Efficiency-sweep table was not saved correctly.")

if not figure_path.exists() or figure_path.stat().st_size == 0:
    raise ValueError("Figure 1 was not saved correctly.")

print()
print(sweep_table_rounded.to_string(index=False))
print()
print(f"Saved table: {table_path}")
print(f"Saved figure: {figure_path}")
print("Efficiency-sweep checks passed.")

# Sensitivity study: repeat the efficiency sweep at three fuel flows.
sensitivity_fuel_flows_kg_per_h = [90, 95, 100]
sensitivity_useful_power_kw = {}
sensitivity_summary_rows = []

for fuel_flow_kg_per_h in sensitivity_fuel_flows_kg_per_h:
    # Convert kg/h to kg/s, multiply by MJ/kg to get MW,
    # then multiply by 1000 to express thermal power in kW.
    sensitivity_thermal_power_kw = (
        fuel_flow_kg_per_h / 3600
        * FUEL_LHV_MJ_PER_KG
        * 1000
    )

    sensitivity_power_values_kw = [
        sensitivity_thermal_power_kw * efficiency_fraction
        for efficiency_fraction in efficiency_fraction_values
    ]

    sensitivity_useful_power_kw[fuel_flow_kg_per_h] = (
        sensitivity_power_values_kw
    )

    index_45_percent = efficiency_percent_values.index(45)
    index_50_percent = efficiency_percent_values.index(50)

    sensitivity_summary_rows.append(
        {
            "fuel_flow_kg_per_h": fuel_flow_kg_per_h,
            "thermal_power_kw": sensitivity_thermal_power_kw,
            "useful_power_45_percent_kw": (
                sensitivity_power_values_kw[index_45_percent]
            ),
            "useful_power_50_percent_kw": (
                sensitivity_power_values_kw[index_50_percent]
            ),
        }
    )

# At every efficiency, 100 kg/h should produce the most useful power,
# followed by 95 kg/h and then 90 kg/h.
for index in range(len(efficiency_percent_values)):
    power_90_kw = sensitivity_useful_power_kw[90][index]
    power_95_kw = sensitivity_useful_power_kw[95][index]
    power_100_kw = sensitivity_useful_power_kw[100][index]

    if not power_90_kw < power_95_kw < power_100_kw:
        raise ValueError(
            "Sensitivity lines are not in the expected order."
        )

# The 100 kg/h sensitivity line must match Figure 1 exactly.
for sensitivity_power_kw, sweep_power_kw in zip(
    sensitivity_useful_power_kw[100],
    useful_power_sweep_kw,
):
    if abs(sensitivity_power_kw - sweep_power_kw) > 1e-9:
        raise ValueError(
            "100 kg/h sensitivity line does not match Figure 1."
        )

# At the same efficiency, useful power should scale directly
# with fuel flow because LHV and efficiency are unchanged.
index_50_percent = efficiency_percent_values.index(50)

for fuel_flow_kg_per_h in (90, 95):
    expected_ratio = fuel_flow_kg_per_h / 100
    actual_ratio = (
        sensitivity_useful_power_kw[fuel_flow_kg_per_h][
            index_50_percent
        ]
        / sensitivity_useful_power_kw[100][index_50_percent]
    )

    if abs(actual_ratio - expected_ratio) > 1e-9:
        raise ValueError(
            "Sensitivity power does not scale with fuel flow."
        )

sensitivity_summary = pd.DataFrame(sensitivity_summary_rows)

# Plot all three fuel-flow cases on one graph.
sensitivity_figure_path = (
    results_folder
    / "figure-2-sensitivity-90-95-100.png"
)

plt.figure(figsize=(9, 5.5))

for fuel_flow_kg_per_h in sensitivity_fuel_flows_kg_per_h:
    plt.plot(
        efficiency_percent_values,
        sensitivity_useful_power_kw[fuel_flow_kg_per_h],
        marker="o",
        markersize=4,
        linewidth=2,
        label=f"{fuel_flow_kg_per_h} kg/h",
    )

plt.title("Useful Power Sensitivity to Fuel Flow")
plt.xlabel("Thermal efficiency (%)")
plt.ylabel("Theoretical useful power (kW)")
plt.xticks(efficiency_percent_values)
plt.ylim(
    0,
    max(sensitivity_useful_power_kw[100]) * 1.08,
)
plt.grid(True, alpha=0.3)
plt.legend(title="Fuel flow")
plt.tight_layout()
plt.savefig(
    sensitivity_figure_path,
    dpi=300,
    bbox_inches="tight",
)
plt.close()

if (
    not sensitivity_figure_path.exists()
    or sensitivity_figure_path.stat().st_size == 0
):
    raise ValueError("Figure 2 was not saved correctly.")

print()
print(
    sensitivity_summary.round(1).to_string(index=False)
)
print()
print(f"Saved figure: {sensitivity_figure_path}")
print("Sensitivity checks passed.")