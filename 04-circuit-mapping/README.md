# Project 4 — Circuit Mapping and Speed Visualisation

## Objective

Draw one Formula 1 qualifying lap as a circuit map from telemetry position
data, colour the map by speed, and mark the high-speed sections and braking
zones. The lap used is Max Verstappen's pole lap from qualifying at the 2025
British Grand Prix at Silverstone: 1:24.892.

## Method

The script is `map.py`, written in Python with tif1, Pandas, NumPy and
Matplotlib. It loads the 2025 British Grand Prix qualifying session, selects
Verstappen's fastest lap, and checks the lap time against the published pole
time of 1:24.892 before doing anything else. The lap telemetry contains 639
data points with position (X and Y), speed in km/h, brake status, and
distance into the lap.

A note on the data source. This project was planned around FastF1, but since
October 2026 Formula 1's timing data sits behind an F1 TV subscription, and
FastF1 now asks for a sign-in. I do not have that subscription, so the script
reads the same timing and telemetry data through tif1, a free library that
serves it from a community cache with no account needed. Its commands mirror
FastF1's, so the method is unchanged. Only the import line differs.

Figure 1 plots the X/Y position points joined in order, with equal axis
scaling so the circuit shape is not stretched. Figure 2 splits the lap into
638 small segments and colours each one by the speed at that point, using the
viridis colour scale, which stays readable for colour-blind viewers. Figure 3
marks the high-speed sections and braking zones on top of the speed map. Red
dots show points over 250 km/h. That threshold is my chosen cut-off for
"high-speed", set before counting anything. Black crosses show points where
the brake was applied. Table 1 records the readings behind the figures.

## Results

![Figure 1 - track outline](results/figure-1-track-outline.png)

![Figure 2 - speed map](results/figure-2-speed-map.png)

![Figure 3 - high-speed sections and braking zones](results/figure-3-speed-map-marked.png)

| Measure | Value |
|---|---|
| Fastest speed (km/h) | 324 |
| Slowest speed (km/h) | 89 |
| Points over 250 km/h | 375 |
| Braking points | 79 |
| Total points | 639 |

The speed map shows a lap spent mostly at high speed. The fastest point,
324 km/h, comes on the long straights, and 375 of the 639 telemetry points
(about 59%) are over 250 km/h. The slowest point, 89 km/h, is at the Loop,
1,033 metres into the lap, where the car is in 3rd gear and already back on
the throttle. Braking is concentrated into seven zones, counted by eye from
the clusters of crosses in Figure 3, with 79 of the 639 points recorded under
braking.

## Limitations

The map shows where the car was fast or slow. It does not show why. Explaining
the speed at any point would need throttle traces, tyre information and
setup data that this project does not use.

The telemetry distance totals 5,821 metres, about 70 metres short of
Silverstone's official lap length of 5,891 metres. The distance is calculated
from sampled position points, and sampling cuts corners slightly in the
calculation. The position coordinates are in tenths of a metre, so the axis
numbers are in data units rather than metres. The shape is unaffected.

This is one lap, by one driver, in one session. It describes that lap, not
the circuit or the car in general. The data also depends on a community
cache staying available. If that cache disappears, the script would need an
F1 TV subscription and FastF1 instead.

## How to run

Install the libraries, then run the script from inside this folder:

```
py -m pip install tif1 pandas matplotlib numpy
py map.py
```

The first run downloads the session and caches it in the `cache` folder, so
later runs are fast. The figures and table are written to the `results`
folder.
