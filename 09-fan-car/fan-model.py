# Project 9, Step 2: downforce against speed, fan against conventional wing
# Same 798 kg comparison car in both cases, so only the downforce source changes.

import csv
import os

from inputs import f1_mass_kg, fan_downforce_model_kg, gravity, wing_downforce_at_250_kg

speeds_kmh = [0, 50, 100, 150, 200, 250]
rows = []

for speed in speeds_kmh:
    wing_downforce_kg = wing_downforce_at_250_kg * (speed / 250) ** 2
    fan_downforce_kg = fan_downforce_model_kg
    wing_total_load_kg = f1_mass_kg + wing_downforce_kg
    fan_total_load_kg = f1_mass_kg + fan_downforce_kg
    rows.append({
        "speed_kmh": speed,
        "wing_downforce_kg": round(wing_downforce_kg, 1),
        "fan_downforce_kg": round(fan_downforce_kg, 1),
        "wing_total_load_kg": round(wing_total_load_kg, 1),
        "fan_total_load_kg": round(fan_total_load_kg, 1),
        "wing_total_load_n": round(wing_total_load_kg * gravity, 1),
        "fan_total_load_n": round(fan_total_load_kg * gravity, 1),
    })

os.makedirs("results", exist_ok=True)
with open("results/downforce-table.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print("Downforce against speed, 798 kg comparison car")
for row in rows:
    print(
        f"{row['speed_kmh']:3d} km/h | wing {row['wing_downforce_kg']:7.1f} kg | "
        f"fan {row['fan_downforce_kg']:7.1f} kg | "
        f"wing load {row['wing_total_load_kg']:7.1f} kg | "
        f"fan load {row['fan_total_load_kg']:7.1f} kg"
    )
print("Saved results/downforce-table.csv")


# Step 3: cornering table, same tyres on both cars
from inputs import mu_f1_slick

cornering_rows = []
for row in rows:
    wing_g = mu_f1_slick * row["wing_total_load_kg"] / f1_mass_kg
    fan_g = mu_f1_slick * row["fan_total_load_kg"] / f1_mass_kg
    cornering_rows.append({
        "speed_kmh": row["speed_kmh"],
        "wing_downforce_kg": row["wing_downforce_kg"],
        "fan_downforce_kg": row["fan_downforce_kg"],
        "wing_max_lateral_g": round(wing_g, 2),
        "fan_max_lateral_g": round(fan_g, 2),
        "fan_advantage_g": round(fan_g - wing_g, 2),
    })

with open("results/cornering-table.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=cornering_rows[0].keys())
    writer.writeheader()
    writer.writerows(cornering_rows)

print()
print("Theoretical cornering limit, mu 1.5 slicks on both cars")
for row in cornering_rows:
    print(
        f"{row['speed_kmh']:3d} km/h | wing {row['wing_max_lateral_g']:.2f} g | "
        f"fan {row['fan_max_lateral_g']:.2f} g | advantage {row['fan_advantage_g']:.2f} g"
    )
print("Saved results/cornering-table.csv")

# Worked check: 20 m radius corner, using the 50 km/h downforce values
import math
wing_a = cornering_rows[1]["wing_max_lateral_g"] * gravity
fan_a = cornering_rows[1]["fan_max_lateral_g"] * gravity
print(f"20 m corner, wing car theoretical max: {math.sqrt(wing_a * 20) * 3.6:.1f} km/h")
print(f"20 m corner, fan car theoretical max: {math.sqrt(fan_a * 20) * 3.6:.1f} km/h")


# Step 4: fan power sensitivity and wing power against speed
from inputs import fan_efficiency, leakage_flows_m3_s, suction_pressure_pa, wing_lift_to_drag

sensitivity_rows = []
for flow in leakage_flows_m3_s:
    power_kw = suction_pressure_pa * flow / fan_efficiency / 1000
    sensitivity_rows.append({
        "leakage_flow_m3_s": flow,
        "fan_power_kw": round(power_kw, 1),
        "case": "manufacturer-anchored, over 80 hp" if flow == leakage_flows_m3_s[-1] else "sensitivity case",
    })

with open("results/fan-sensitivity-table.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=sensitivity_rows[0].keys())
    writer.writeheader()
    writer.writerows(sensitivity_rows)

anchored_fan_power_kw = sensitivity_rows[-1]["fan_power_kw"]
power_rows = []
for row in rows:
    wing_drag_n = row["wing_downforce_kg"] * gravity / wing_lift_to_drag
    wing_power_kw = wing_drag_n * (row["speed_kmh"] / 3.6) / 1000
    power_rows.append({
        "speed_kmh": row["speed_kmh"],
        "wing_downforce_kg": row["wing_downforce_kg"],
        "wing_power_kw": round(wing_power_kw, 1),
        "fan_downforce_kg": row["fan_downforce_kg"],
        "fan_power_anchored_kw": anchored_fan_power_kw,
    })

with open("results/fan-power-table.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=power_rows[0].keys())
    writer.writeheader()
    writer.writerows(power_rows)

print()
print("Fan power sensitivity, suction pressure 9810 Pa, efficiency 0.70")
for row in sensitivity_rows:
    print(f"{row['leakage_flow_m3_s']:.2f} m3/s | {row['fan_power_kw']:.1f} kW | {row['case']}")
print("Saved results/fan-sensitivity-table.csv")
print()
print("Power cost against speed, wing actual downforce against anchored fan")
for row in power_rows:
    print(
        f"{row['speed_kmh']:3d} km/h | wing {row['wing_power_kw']:6.1f} kW for "
        f"{row['wing_downforce_kg']:.0f} kg | fan {row['fan_power_anchored_kw']:.1f} kW for "
        f"{row['fan_downforce_kg']:.0f} kg"
    )
print("Saved results/fan-power-table.csv")