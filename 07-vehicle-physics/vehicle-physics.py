"""Vehicle physics: static distribution, braking and cornering load transfer.

The spreadsheet model was built first. This script independently rebuilds
the same calculations and exports the braking and cornering tables as CSV
files for checking against the spreadsheet.
"""

import csv
from pathlib import Path

import matplotlib.pyplot as plt


BASE_DIR = Path(__file__).resolve().parent
RESULTS_DIR = BASE_DIR / "results"

# Inputs. The first three values reuse the Project 6 baseline car.
TOTAL_MASS_KG = 798.0
WHEELBASE_MM = 3600.0
COG_POSITION_FROM_FRONT_AXLE_MM = 1971.0

# Assumptions, labelled as assumptions in the spreadsheet.
COG_HEIGHT_MM = 300.0
TRACK_WIDTH_MM = 1600.0
FRONT_ROLL_STIFFNESS_SHARE = 0.55
REAR_ROLL_STIFFNESS_SHARE = 1.0 - FRONT_ROLL_STIFFNESS_SHARE


def build_braking_rows(front_axle_load_kg, rear_axle_load_kg):
    rows = []

    for step in range(11):
        braking_g = step * 0.5
        transfer_kg = (
            TOTAL_MASS_KG
            * braking_g
            * COG_HEIGHT_MM
            / WHEELBASE_MM
        )
        front_load_kg = front_axle_load_kg + transfer_kg
        rear_load_kg = rear_axle_load_kg - transfer_kg

        rows.append(
            {
                "braking_deceleration_g": f"{braking_g:.1f}",
                "load_transfer_to_front_axle_kg": f"{transfer_kg:.1f}",
                "front_axle_load_kg": f"{front_load_kg:.1f}",
                "rear_axle_load_kg": f"{rear_load_kg:.1f}",
                "total_load_check_kg": f"{front_load_kg + rear_load_kg:.1f}",
                "front_axle_share_percent": (
                    f"{100.0 * front_load_kg / TOTAL_MASS_KG:.2f}"
                ),
            }
        )

    return rows


def build_cornering_rows(front_wheel_load_kg, rear_wheel_load_kg):
    rows = []

    for step in range(9):
        lateral_g = step * 0.5
        total_transfer_kg = (
            TOTAL_MASS_KG
            * lateral_g
            * COG_HEIGHT_MM
            / TRACK_WIDTH_MM
        )
        front_transfer_kg = (
            total_transfer_kg * FRONT_ROLL_STIFFNESS_SHARE
        )
        rear_transfer_kg = (
            total_transfer_kg * REAR_ROLL_STIFFNESS_SHARE
        )

        front_outside_kg = front_wheel_load_kg + front_transfer_kg
        front_inside_kg = front_wheel_load_kg - front_transfer_kg
        rear_outside_kg = rear_wheel_load_kg + rear_transfer_kg
        rear_inside_kg = rear_wheel_load_kg - rear_transfer_kg
        total_check_kg = (
            front_outside_kg
            + front_inside_kg
            + rear_outside_kg
            + rear_inside_kg
        )

        rows.append(
            {
                "lateral_acceleration_g": f"{lateral_g:.1f}",
                "total_load_transfer_kg": f"{total_transfer_kg:.1f}",
                "front_axle_transfer_kg": f"{front_transfer_kg:.1f}",
                "rear_axle_transfer_kg": f"{rear_transfer_kg:.1f}",
                "front_outside_wheel_load_kg": f"{front_outside_kg:.1f}",
                "front_inside_wheel_load_kg": f"{front_inside_kg:.1f}",
                "rear_outside_wheel_load_kg": f"{rear_outside_kg:.1f}",
                "rear_inside_wheel_load_kg": f"{rear_inside_kg:.1f}",
                "total_load_check_kg": f"{total_check_kg:.1f}",
            }
        )

    return rows


def write_csv(filename, rows):
    RESULTS_DIR.mkdir(exist_ok=True)
    path = RESULTS_DIR / filename

    with path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    return path


def plot_braking(rows):
    braking_g = [float(row["braking_deceleration_g"]) for row in rows]
    front_load_kg = [float(row["front_axle_load_kg"]) for row in rows]
    rear_load_kg = [float(row["rear_axle_load_kg"]) for row in rows]

    plt.figure(figsize=(9, 5.5))
    plt.plot(
        braking_g,
        front_load_kg,
        marker="o",
        linewidth=2,
        label="Front axle load",
    )
    plt.plot(
        braking_g,
        rear_load_kg,
        marker="o",
        linewidth=2,
        label="Rear axle load",
    )
    plt.axhline(0, color="black", linewidth=1)
    plt.annotate(
        f"Rear axle at 5.0 g: {rear_load_kg[-1]:.1f} kg",
        xy=(braking_g[-1], rear_load_kg[-1]),
        xytext=(3.35, 175),
        arrowprops={"arrowstyle": "->"},
    )
    plt.xlabel("Braking deceleration (g)")
    plt.ylabel("Axle load (kg-equivalent)")
    plt.title("Longitudinal load transfer under braking")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()

    path = RESULTS_DIR / "figure-1-braking-loads.png"
    plt.savefig(path, dpi=300)
    plt.close()
    return path


def plot_cornering(rows, front_unloading_g, rear_unloading_g):
    lateral_g = [float(row["lateral_acceleration_g"]) for row in rows]
    front_outside_kg = [
        float(row["front_outside_wheel_load_kg"]) for row in rows
    ]
    front_inside_kg = [
        float(row["front_inside_wheel_load_kg"]) for row in rows
    ]
    rear_outside_kg = [
        float(row["rear_outside_wheel_load_kg"]) for row in rows
    ]
    rear_inside_kg = [
        float(row["rear_inside_wheel_load_kg"]) for row in rows
    ]

    plt.figure(figsize=(9, 5.5))
    plt.plot(
        lateral_g,
        front_outside_kg,
        marker="o",
        linewidth=2,
        label="Front outside wheel",
    )
    plt.plot(
        lateral_g,
        front_inside_kg,
        marker="o",
        linewidth=2,
        label="Front inside wheel",
    )
    plt.plot(
        lateral_g,
        rear_outside_kg,
        marker="o",
        linewidth=2,
        label="Rear outside wheel",
    )
    plt.plot(
        lateral_g,
        rear_inside_kg,
        marker="o",
        linewidth=2,
        label="Rear inside wheel",
    )
    plt.axhline(0, color="black", linewidth=1)
    plt.axvline(
        front_unloading_g,
        color="grey",
        linestyle="--",
        linewidth=1,
        label=f"Front inside unloading: {front_unloading_g:.2f} g",
    )
    plt.axvline(
        rear_unloading_g,
        color="grey",
        linestyle=":",
        linewidth=1,
        label=f"Rear inside unloading: {rear_unloading_g:.2f} g",
    )
    plt.text(
        0.08,
        -132,
        "Below zero: model predicts inside-wheel unloading\n"
        "because aerodynamic downforce is not included",
        fontsize=9,
    )
    plt.xlabel("Lateral acceleration (g)")
    plt.ylabel("Wheel load (kg-equivalent)")
    plt.title("Lateral load transfer in cornering")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()

    path = RESULTS_DIR / "figure-2-cornering-loads.png"
    plt.savefig(path, dpi=300)
    plt.close()
    return path

def main():
    distance_cog_to_rear_axle_mm = (
        WHEELBASE_MM - COG_POSITION_FROM_FRONT_AXLE_MM
    )
    front_weight_share = (
        distance_cog_to_rear_axle_mm / WHEELBASE_MM
    )
    rear_weight_share = (
        COG_POSITION_FROM_FRONT_AXLE_MM / WHEELBASE_MM
    )

    front_axle_load_kg = TOTAL_MASS_KG * front_weight_share
    rear_axle_load_kg = TOTAL_MASS_KG * rear_weight_share
    front_wheel_load_kg = front_axle_load_kg / 2.0
    rear_wheel_load_kg = rear_axle_load_kg / 2.0

    total_transfer_per_g_kg = (
        TOTAL_MASS_KG * COG_HEIGHT_MM / TRACK_WIDTH_MM
    )
    front_unloading_g = front_wheel_load_kg / (
        total_transfer_per_g_kg * FRONT_ROLL_STIFFNESS_SHARE
    )
    rear_unloading_g = rear_wheel_load_kg / (
        total_transfer_per_g_kg * REAR_ROLL_STIFFNESS_SHARE
    )

    braking_rows = build_braking_rows(
        front_axle_load_kg,
        rear_axle_load_kg,
    )
    cornering_rows = build_cornering_rows(
        front_wheel_load_kg,
        rear_wheel_load_kg,
    )

    braking_path = write_csv(
        "table-braking-sweep.csv",
        braking_rows,
    )
    cornering_path = write_csv(
        "table-cornering-sweep.csv",
        cornering_rows,
    )
    braking_figure_path = plot_braking(braking_rows)
    cornering_figure_path = plot_cornering(
        cornering_rows,
        front_unloading_g,
        rear_unloading_g,
    )
    

    print("Static weight distribution")
    print(f"Front axle: {front_axle_load_kg:.1f} kg "
          f"({100.0 * front_weight_share:.2f}%)")
    print(f"Rear axle: {rear_axle_load_kg:.1f} kg "
          f"({100.0 * rear_weight_share:.2f}%)")
    print(f"Front wheel: {front_wheel_load_kg:.1f} kg")
    print(f"Rear wheel: {rear_wheel_load_kg:.1f} kg")
    print()
    print("Braking check at 5.0 g")
    print(braking_rows[-1])
    print()
    print("Cornering check at 4.0 g")
    print(cornering_rows[-1])
    print()
    print(f"Front inside wheel unloading threshold: "
          f"{front_unloading_g:.2f} g")
    print(f"Rear inside wheel unloading threshold: "
          f"{rear_unloading_g:.2f} g")
    print()
    print(f"Wrote {braking_path}")
    print(f"Wrote {cornering_path}")
    print(f"Wrote {braking_figure_path}")
    print(f"Wrote {cornering_figure_path}")


if __name__ == "__main__":
    main()