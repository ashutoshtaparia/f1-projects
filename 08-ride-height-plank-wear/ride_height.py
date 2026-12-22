"""Project 8: Ride Height vs. Plank Wear.

This script builds a simplified speed-dependent downforce and
suspension-compression model. It calculates total downforce, splits
that load between the axles and corners, converts corner load into
deflection and running clearance, estimates plank-contact speed, and
compares static ride height and stiffness combinations.

The model predicts plank-contact risk. It does not predict plank
wear in millimetres.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from inputs import (
    AERO_BALANCE_FRONT,
    AERO_BALANCE_REAR,
    AIR_DENSITY_KG_M3,
    CAR_MASS_KG,
    DOWNFORCE_COEFFICIENT,
    GRAVITY_M_S2,
    HEADLINE_SPEED_KMH,
    REFERENCE_AREA_M2,
    SPEEDS_KMH,
    SPRING_STIFFNESS_N_PER_MM,
    STATIC_RIDE_HEIGHT_MM,
)


# Trade-off study definition. The 5 mm margin at 350 km/h is a simple
# allowance for effects the model does not include, such as bumps,
# kerbs, tyre compression and changes in aerodynamic coefficient.
TRADE_OFF_RIDE_HEIGHTS_MM = (30.0, 35.0, 40.0, 45.0, 50.0)
MIN_CLEARANCE_MARGIN_350KMH_MM = 5.0


def build_downforce_table() -> pd.DataFrame:
    """Return downforce at each speed in the study sweep."""
    rows = []

    for speed_kmh in SPEEDS_KMH:
        speed_ms = speed_kmh / 3.6
        dynamic_pressure_pa = 0.5 * AIR_DENSITY_KG_M3 * speed_ms**2
        downforce_n = (
            dynamic_pressure_pa
            * DOWNFORCE_COEFFICIENT
            * REFERENCE_AREA_M2
        )

        rows.append(
            {
                "speed_kmh": speed_kmh,
                "speed_ms": round(speed_ms, 2),
                "dynamic_pressure_pa": round(dynamic_pressure_pa, 1),
                "downforce_n": round(downforce_n, 1),
                "downforce_kn": round(downforce_n / 1000, 2),
                "equivalent_mass_kg": round(
                    downforce_n / GRAVITY_M_S2, 1
                ),
                "downforce_to_weight": round(
                    downforce_n / (CAR_MASS_KG * GRAVITY_M_S2), 3
                ),
            }
        )

    return pd.DataFrame(rows)


def build_corner_load_table(
    downforce_table: pd.DataFrame,
) -> pd.DataFrame:
    """Split total downforce by axle, then by corner."""
    rows = []

    for _, row in downforce_table.iterrows():
        total_downforce_n = row["downforce_n"]
        front_axle_n = total_downforce_n * AERO_BALANCE_FRONT
        rear_axle_n = total_downforce_n * AERO_BALANCE_REAR

        rows.append(
            {
                "speed_kmh": int(row["speed_kmh"]),
                "total_downforce_n": round(total_downforce_n, 1),
                "front_axle_n": round(front_axle_n, 1),
                "rear_axle_n": round(rear_axle_n, 1),
                "front_corner_n": round(front_axle_n / 2, 1),
                "rear_corner_n": round(rear_axle_n / 2, 1),
                "axle_sum_check_n": round(
                    front_axle_n + rear_axle_n - total_downforce_n, 1
                ),
            }
        )

    return pd.DataFrame(rows)


def build_deflection_table(
    corner_table: pd.DataFrame,
) -> pd.DataFrame:
    """Return front and rear deflection at the headline speed."""
    headline = corner_table.loc[
        corner_table["speed_kmh"] == HEADLINE_SPEED_KMH
    ].iloc[0]

    rows = []

    for case, stiffness in SPRING_STIFFNESS_N_PER_MM.items():
        front_deflection_mm = headline["front_corner_n"] / stiffness
        rear_deflection_mm = headline["rear_corner_n"] / stiffness

        rows.append(
            {
                "stiffness_case": case,
                "stiffness_n_per_mm": stiffness,
                "front_corner_load_n": headline["front_corner_n"],
                "front_deflection_mm": round(front_deflection_mm, 1),
                "rear_corner_load_n": headline["rear_corner_n"],
                "rear_deflection_mm": round(rear_deflection_mm, 1),
                "limiting_corner": (
                    "rear"
                    if rear_deflection_mm > front_deflection_mm
                    else "front"
                ),
                "limiting_deflection_mm": round(
                    max(front_deflection_mm, rear_deflection_mm), 1
                ),
            }
        )

    return pd.DataFrame(rows)


def build_clearance_table(
    corner_table: pd.DataFrame,
) -> pd.DataFrame:
    """Return limiting rear clearance across the speed sweep."""
    rows = []

    for _, row in corner_table.iterrows():
        result = {
            "speed_kmh": int(row["speed_kmh"]),
            "rear_corner_load_n": row["rear_corner_n"],
        }

        for case, stiffness in SPRING_STIFFNESS_N_PER_MM.items():
            deflection_mm = row["rear_corner_n"] / stiffness
            clearance_mm = STATIC_RIDE_HEIGHT_MM - deflection_mm

            result[f"{case}_deflection_mm"] = round(deflection_mm, 1)
            result[f"{case}_clearance_mm"] = round(clearance_mm, 1)

        rows.append(result)

    return pd.DataFrame(rows)


def build_contact_risk_table(
    deflection_table: pd.DataFrame,
    clearance_table: pd.DataFrame,
) -> pd.DataFrame:
    """Calculate the speed where limiting clearance reaches zero."""
    fastest_row = clearance_table.loc[
        clearance_table["speed_kmh"].idxmax()
    ]
    rows = []

    for _, row in deflection_table.iterrows():
        case = row["stiffness_case"]
        stiffness = row["stiffness_n_per_mm"]
        deflection_300_mm = row["rear_corner_load_n"] / stiffness

        # Deflection grows with speed squared, so contact speed
        # scales with the square root of the clearance ratio.
        contact_speed_kmh = HEADLINE_SPEED_KMH * (
            STATIC_RIDE_HEIGHT_MM / deflection_300_mm
        ) ** 0.5

        rows.append(
            {
                "stiffness_case": case,
                "stiffness_n_per_mm": stiffness,
                "contact_speed_kmh": round(contact_speed_kmh, 1),
                "contact_within_sweep": contact_speed_kmh <= 350,
                "clearance_300kmh_mm": round(
                    STATIC_RIDE_HEIGHT_MM - deflection_300_mm, 1
                ),
                "clearance_350kmh_mm": fastest_row[
                    f"{case}_clearance_mm"
                ],
            }
        )

    return pd.DataFrame(rows)


def build_trade_off_table(
    corner_table: pd.DataFrame,
) -> pd.DataFrame:
    """Compare static ride height and stiffness combinations."""
    headline = corner_table.loc[
        corner_table["speed_kmh"] == HEADLINE_SPEED_KMH
    ].iloc[0]
    fastest = corner_table.loc[corner_table["speed_kmh"].idxmax()]

    rows = []

    for static_ride_height_mm in TRADE_OFF_RIDE_HEIGHTS_MM:
        for case, stiffness in SPRING_STIFFNESS_N_PER_MM.items():
            deflection_300_mm = headline["rear_corner_n"] / stiffness
            deflection_350_mm = fastest["rear_corner_n"] / stiffness
            clearance_300_mm = (
                static_ride_height_mm - deflection_300_mm
            )
            clearance_350_mm = (
                static_ride_height_mm - deflection_350_mm
            )
            contact_speed_kmh = HEADLINE_SPEED_KMH * (
                static_ride_height_mm / deflection_300_mm
            ) ** 0.5

            rows.append(
                {
                    "static_ride_height_mm": static_ride_height_mm,
                    "stiffness_case": case,
                    "stiffness_n_per_mm": stiffness,
                    "clearance_300kmh_mm": round(clearance_300_mm, 1),
                    "clearance_350kmh_mm": round(clearance_350_mm, 1),
                    "contact_speed_kmh": round(contact_speed_kmh, 1),
                    "meets_margin_at_350kmh": (
                        clearance_350_mm
                        >= MIN_CLEARANCE_MARGIN_350KMH_MM
                    ),
                }
            )

    return pd.DataFrame(rows)


def select_recommendation(trade_off_table: pd.DataFrame) -> pd.Series:
    """Select the lowest ride height that keeps the required margin.

    If two cases share the same ride height, the softer stiffness is
    selected first because it should be more compliant over bumps.
    """
    eligible = trade_off_table.loc[
        trade_off_table["meets_margin_at_350kmh"]
    ].sort_values(
        ["static_ride_height_mm", "stiffness_n_per_mm"]
    )

    if eligible.empty:
        raise ValueError(
            "No trade-off case keeps the required clearance margin."
        )

    return eligible.iloc[0]


def plot_downforce(table: pd.DataFrame, output_path: Path) -> None:
    """Save Figure 1, with the headline speed annotated."""
    headline = table.loc[
        table["speed_kmh"] == HEADLINE_SPEED_KMH
    ].iloc[0]

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(
        table["speed_kmh"],
        table["downforce_kn"],
        marker="o",
        linewidth=2,
    )

    ax.annotate(
        f"{HEADLINE_SPEED_KMH} km/h\n"
        f"{headline['downforce_kn']:.2f} kN",
        xy=(headline["speed_kmh"], headline["downforce_kn"]),
        xytext=(215, 29),
        arrowprops={"arrowstyle": "->"},
    )

    ax.set_title("Downforce vs. Speed")
    ax.set_xlabel("Speed (km/h)")
    ax.set_ylabel("Downforce (kN)")
    ax.set_xticks(SPEEDS_KMH)
    ax.set_xlim(40, 360)
    ax.set_ylim(0, 38)
    ax.grid(True, alpha=0.3)

    fig.tight_layout()
    fig.savefig(output_path, dpi=200)
    plt.close(fig)


def plot_clearance(
    clearance_table: pd.DataFrame,
    contact_table: pd.DataFrame,
    output_path: Path,
) -> None:
    """Save Figure 2, with the plank-contact line marked."""
    soft_contact = contact_table.loc[
        contact_table["stiffness_case"] == "soft"
    ].iloc[0]

    fig, ax = plt.subplots(figsize=(10, 6))

    for case, stiffness in SPRING_STIFFNESS_N_PER_MM.items():
        ax.plot(
            clearance_table["speed_kmh"],
            clearance_table[f"{case}_clearance_mm"],
            marker="o",
            linewidth=2,
            label=f"{case} ({stiffness} N/mm)",
        )

    ax.axhline(0, color="black", linewidth=1.2)
    ax.text(55, 1.5, "Plank contact begins", va="bottom")

    ax.annotate(
        f"Soft contact\n{soft_contact['contact_speed_kmh']:.1f} km/h",
        xy=(soft_contact["contact_speed_kmh"], 0),
        xytext=(180, -20),
        arrowprops={"arrowstyle": "->"},
    )

    ax.set_title("Running Clearance vs. Speed")
    ax.set_xlabel("Speed (km/h)")
    ax.set_ylabel("Limiting (rear) clearance (mm)")
    ax.set_xticks(SPEEDS_KMH)
    ax.set_xlim(40, 360)
    ax.set_ylim(-28, 42)
    ax.grid(True, alpha=0.3)
    ax.legend(title="Effective stiffness")

    fig.tight_layout()
    fig.savefig(output_path, dpi=200)
    plt.close(fig)


def main() -> None:
    results_dir = Path(__file__).resolve().parent / "results"
    results_dir.mkdir(exist_ok=True)

    table = build_downforce_table()
    corner_table = build_corner_load_table(table)
    deflection_table = build_deflection_table(corner_table)
    clearance_table = build_clearance_table(corner_table)
    contact_table = build_contact_risk_table(
        deflection_table, clearance_table
    )
    trade_off_table = build_trade_off_table(corner_table)
    recommendation = select_recommendation(trade_off_table)

    # Basic sanity checks before saving anything.
    assert HEADLINE_SPEED_KMH in SPEEDS_KMH
    assert table["downforce_n"].is_monotonic_increasing
    assert (corner_table["axle_sum_check_n"].abs() < 0.05).all()

    table_path = results_dir / "table-downforce-sweep.csv"
    corner_table_path = results_dir / "table-corner-loads.csv"
    deflection_table_path = (
        results_dir / "table-deflection-300kmh.csv"
    )
    clearance_table_path = results_dir / "table-clearance-sweep.csv"
    contact_table_path = results_dir / "table-contact-risk.csv"
    trade_off_table_path = results_dir / "table-trade-off.csv"
    figure_path = results_dir / "figure-1-downforce-vs-speed.png"
    clearance_figure_path = (
        results_dir / "figure-2-clearance-vs-speed.png"
    )

    table.to_csv(table_path, index=False)
    corner_table.to_csv(corner_table_path, index=False)
    deflection_table.to_csv(deflection_table_path, index=False)
    clearance_table.to_csv(clearance_table_path, index=False)
    contact_table.to_csv(contact_table_path, index=False)
    trade_off_table.to_csv(trade_off_table_path, index=False)
    plot_downforce(table, figure_path)
    plot_clearance(
        clearance_table, contact_table, clearance_figure_path
    )

    print(table.to_string(index=False))
    print()
    print(corner_table.to_string(index=False))
    print()
    print(deflection_table.to_string(index=False))
    print()
    print(clearance_table.to_string(index=False))
    print()
    print(contact_table.to_string(index=False))
    print()
    print(trade_off_table.to_string(index=False))
    print()
    print(
        "Recommended setup: "
        f"{recommendation['stiffness_case']} "
        f"({int(recommendation['stiffness_n_per_mm'])} N/mm), "
        f"{recommendation['static_ride_height_mm']:.1f} mm "
        "static ride height"
    )
    print(
        "Clearance at 300 km/h: "
        f"{recommendation['clearance_300kmh_mm']:.1f} mm"
    )
    print(
        "Clearance at 350 km/h: "
        f"{recommendation['clearance_350kmh_mm']:.1f} mm"
    )
    print(
        "Calculated contact speed: "
        f"{recommendation['contact_speed_kmh']:.1f} km/h"
    )
    print(
        "Selection rule: lowest static ride height keeping at least "
        f"{MIN_CLEARANCE_MARGIN_350KMH_MM:.1f} mm clearance "
        "at 350 km/h."
    )
    print()
    print("Saved results/table-downforce-sweep.csv")
    print("Saved results/table-corner-loads.csv")
    print("Saved results/table-deflection-300kmh.csv")
    print("Saved results/table-clearance-sweep.csv")
    print("Saved results/table-contact-risk.csv")
    print("Saved results/table-trade-off.csv")
    print("Saved results/figure-1-downforce-vs-speed.png")
    print("Saved results/figure-2-clearance-vs-speed.png")


if __name__ == "__main__":
    main()
