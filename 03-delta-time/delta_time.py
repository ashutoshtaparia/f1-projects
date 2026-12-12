import pandas as pd

# Change this number to choose a different reference lap.
# Leave it as None to use the fastest lap automatically.
REFERENCE_LAP = None

df = pd.read_csv("laps.csv")

# Total lap time = sector 1 + sector 2 + sector 3
df["total"] = df["sector1"] + df["sector2"] + df["sector3"]

if REFERENCE_LAP is None:
    ref_row = df.loc[df["total"].idxmin()]
else:
    ref_row = df.loc[df["lap"] == REFERENCE_LAP].iloc[0]

ref_lap = int(ref_row["lap"])
ref_s1 = ref_row["sector1"]
ref_s2 = ref_row["sector2"]
ref_s3 = ref_row["sector3"]

print(f"Reference lap: {ref_lap}")
print(f"Sector 1: {ref_s1:.3f}  Sector 2: {ref_s2:.3f}  Sector 3: {ref_s3:.3f}")
print(f"Total: {ref_row['total']:.3f} seconds")

# Sector deltas: positive = slower than reference, negative = faster
df["delta_s1"] = (df["sector1"] - ref_s1).round(3)
df["delta_s2"] = (df["sector2"] - ref_s2).round(3)
df["delta_s3"] = (df["sector3"] - ref_s3).round(3)

# Cumulative delta: the gap building up across the lap
df["cum_s1"] = df["delta_s1"]
df["cum_s2"] = (df["delta_s1"] + df["delta_s2"]).round(3)
df["cum_s3"] = (df["delta_s1"] + df["delta_s2"] + df["delta_s3"]).round(3)

print(df[["lap", "delta_s1", "delta_s2", "delta_s3", "cum_s1", "cum_s2", "cum_s3"]].to_string(index=False))
import os
import matplotlib.pyplot as plt

# Signed delta table: negative = faster, positive = slower
print("\nSector deltas vs reference lap (seconds). Negative = faster, positive = slower.")
for _, row in df.iterrows():
    print(f"Lap {int(row['lap']):2d}  S1 {row['delta_s1']:+.3f}  S2 {row['delta_s2']:+.3f}  S3 {row['delta_s3']:+.3f}  Lap {row['cum_s3']:+.3f}")

# Bar chart of cumulative delta by lap
os.makedirs("results", exist_ok=True)
colours = ["green" if v < 0 else "red" for v in df["cum_s3"]]
plt.figure(figsize=(10, 5))
plt.bar(df["lap"].astype(str), df["cum_s3"], color=colours)
plt.axhline(0, color="black", linewidth=0.8)
plt.title("Cumulative delta vs reference lap 4 (seconds). Negative = faster, positive = slower")
plt.xlabel("Lap")
plt.ylabel("Cumulative delta (seconds)")
plt.tight_layout()
plt.savefig("results/figure-1-cumulative-delta.png", dpi=150)
print("Chart saved to results/figure-1-cumulative-delta.png")

# Fastest sector in each column (the purple sectors)
best_s1 = df["sector1"].min()
best_s2 = df["sector2"].min()
best_s3 = df["sector3"].min()

print("\nFastest sectors (purple):")
print(f"Sector 1: {best_s1:.3f} on lap {int(df.loc[df['sector1'].idxmin(), 'lap'])}")
print(f"Sector 2: {best_s2:.3f} on lap {int(df.loc[df['sector2'].idxmin(), 'lap'])}")
print(f"Sector 3: {best_s3:.3f} on lap {int(df.loc[df['sector3'].idxmin(), 'lap'])}")

# Coloured timing table. The code chooses every colour:
# purple = fastest sector overall, green = faster than reference,
# white = equal to reference, red = slower than reference
fig, ax = plt.subplots(figsize=(10, 4.5))
ax.axis("off")
ax.set_title("Sector times vs reference lap 4\nPurple = fastest sector, green = faster than reference, red = slower", pad=12)

table_data = []
cell_colours = []
for _, row in df.iterrows():
    table_data.append([int(row["lap"]), f"{row['sector1']:.3f}", f"{row['sector2']:.3f}", f"{row['sector3']:.3f}", f"{row['total']:.3f}"])
    colours_row = ["#eeeeee"]
    for sector, delta_col, best in [("sector1", "delta_s1", best_s1), ("sector2", "delta_s2", best_s2), ("sector3", "delta_s3", best_s3)]:
        if row[sector] == best:
            colours_row.append("#b388ff")
        elif row[delta_col] < 0:
            colours_row.append("#a5d6a7")
        elif row[delta_col] == 0:
            colours_row.append("white")
        else:
            colours_row.append("#ef9a9a")
    colours_row.append("#eeeeee")
    cell_colours.append(colours_row)

table = ax.table(cellText=table_data,
                 colLabels=["Lap", "Sector 1", "Sector 2", "Sector 3", "Lap time"],
                 cellColours=cell_colours,
                 loc="center")
table.auto_set_font_size(False)
table.set_fontsize(11)
table.scale(1, 1.6)
plt.tight_layout()
plt.savefig("results/table-deltas.png", dpi=150)
print("Coloured table saved to results/table-deltas.png")

# Save the full delta table as a CSV
df.to_csv("results/table-deltas.csv", index=False)
print("Delta table saved to results/table-deltas.csv")

# Theoretical best lap = the three purple sectors added together
theoretical_best = round(best_s1 + best_s2 + best_s3, 3)
actual_best = round(df["total"].min(), 3)
gap = round(actual_best - theoretical_best, 3)

print(f"\nTheoretical best lap: {theoretical_best:.3f} seconds")
print(f"Actual best lap: {actual_best:.3f} seconds")
print(f"Gap: {gap:.3f} seconds")