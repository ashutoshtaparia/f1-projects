import tif1 as ff1
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection

ff1.Cache.enable_cache('cache')
session = ff1.get_session(2025, 'British Grand Prix', 'Q')
session.load()
lap = session.laps.pick_driver('VER').pick_fastest()
print(lap['LapTime'])
print(lap['Driver'], lap['Team'])
tel = lap.get_telemetry().add_distance()
print(tel[['X', 'Y', 'Speed', 'Brake', 'Distance']].head())
print(len(tel))
print(tel['Distance'].max())
fig, ax = plt.subplots()
ax.plot(tel['X'], tel['Y'], color='black')
ax.set_aspect('equal', adjustable='box')
ax.set_title('Silverstone - Verstappen pole lap outline')
plt.savefig('results/figure-1-track-outline.png', dpi=200)
plt.show()
points = np.array([tel['X'], tel['Y']]).T.reshape(-1, 1, 2)
segments = np.concatenate([points[:-1], points[1:]], axis=1)
norm = plt.Normalize(tel['Speed'].min(), tel['Speed'].max())
lc = LineCollection(segments, cmap='viridis', norm=norm)
lc.set_array(tel['Speed'])
lc.set_linewidth(3)

fig, ax = plt.subplots()
ax.add_collection(lc)
ax.autoscale()
ax.set_aspect('equal', adjustable='box')
ax.set_title('Silverstone - speed map, Verstappen pole lap')
fig.colorbar(lc, ax=ax, label='Speed (km/h)')
plt.savefig('results/figure-2-speed-map.png', dpi=200)
plt.show()
lc2 = LineCollection(segments, cmap='viridis', norm=norm)
lc2.set_array(tel['Speed'])
lc2.set_linewidth(3)

fig, ax = plt.subplots()
ax.add_collection(lc2)
ax.autoscale()
ax.set_aspect('equal', adjustable='box')

fast = tel[tel['Speed'] > 250]
braking = tel[tel['Brake'].astype(int) > 0]
ax.scatter(fast['X'], fast['Y'], color='red', s=8, label='Over 250 km/h')
ax.scatter(braking['X'], braking['Y'], color='black', marker='x', s=30, label='Braking')

ax.set_title('Silverstone - high-speed sections and braking zones')
ax.legend()
fig.colorbar(lc2, ax=ax, label='Speed (km/h)')
plt.savefig('results/figure-3-speed-map-marked.png', dpi=200)
plt.show()
readings = pd.DataFrame({
    'Measure': ['Fastest speed (km/h)', 'Slowest speed (km/h)',
                'Points over 250 km/h', 'Braking points', 'Total points'],
    'Value': [tel['Speed'].max(), tel['Speed'].min(),
              len(fast), len(braking), len(tel)]
})
print(readings)
readings.to_csv('results/table-1-map-readings.csv', index=False)
print(tel.loc[tel['Speed'].idxmin()])