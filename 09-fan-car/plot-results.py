# Project 9, Step 5: plots from the CSV tables in results/

import csv
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def read_csv(path):
    with open(path, newline="") as file:
        return list(csv.DictReader(file))


os.makedirs("results", exist_ok=True)
downforce = read_csv("results/downforce-table.csv")
cornering = read_csv("results/cornering-table.csv")
power = read_csv("results/fan-power-table.csv")

speeds = [float(row["speed_kmh"]) for row in downforce]

# Figure 1: downforce against speed
plt.figure(figsize=(10, 6))
plt.plot(speeds, [float(r["wing_downforce_kg"]) for r in downforce],
         marker="o", linewidth=2.5, label="Conventional wing")
plt.plot(speeds, [float(r["fan_downforce_kg"]) for r in downforce],
         marker="s", linewidth=2.5, label="Fan, maximum")
plt.xlabel("Speed (km/h)")
plt.ylabel("Downforce (kg)")
plt.title("Figure 1 - Downforce against speed: fan against conventional wing")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("results/figure-1-downforce-vs-speed.png", dpi=200)
plt.close()

# Figure 2: theoretical cornering limit against speed
plt.figure(figsize=(10, 6))
plt.plot(speeds, [float(r["wing_max_lateral_g"]) for r in cornering],
         marker="o", linewidth=2.5, label="Conventional wing, theoretical")
plt.plot(speeds, [float(r["fan_max_lateral_g"]) for r in cornering],
         marker="s", linewidth=2.5, label="Fan, theoretical ceiling")
plt.axhline(3.0, linestyle="--", linewidth=1.5,
            label="Production PURE quoted cornering, 3g (different variant)")
plt.xlabel("Speed (km/h)")
plt.ylabel("Maximum lateral acceleration (g)")
plt.title("Figure 2 - Theoretical cornering limit against speed, mu 1.5 slicks")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("results/figure-2-cornering-vs-speed.png", dpi=200)
plt.close()

# Figure 3: power cost against speed
plt.figure(figsize=(10, 6))
plt.plot(speeds, [float(r["wing_power_kw"]) for r in power],
         marker="o", linewidth=2.5, label="Wing, power for its actual downforce")
plt.plot(speeds, [float(r["fan_power_anchored_kw"]) for r in power],
         marker="s", linewidth=2.5, label="Fan, manufacturer-anchored (over 80 hp)")
plt.fill_between(speeds, 7.0, 59.7, alpha=0.15,
                 label="Fan sensitivity range, 7.0 to 59.7 kW")
plt.annotate("near 150 km/h: similar power,\n720 kg wing against 2,000 kg fan",
             xy=(150, 58.9), xytext=(70, 150),
             arrowprops=dict(arrowstyle="->"))
plt.xlabel("Speed (km/h)")
plt.ylabel("Power cost (kW)")
plt.title("Figure 3 - Power cost against speed: anchored fan against wing")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("results/figure-3-power-vs-speed.png", dpi=200)
plt.close()

print("Saved results/figure-1-downforce-vs-speed.png")
print("Saved results/figure-2-cornering-vs-speed.png")
print("Saved results/figure-3-power-vs-speed.png")