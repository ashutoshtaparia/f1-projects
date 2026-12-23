# F1 Projects

A collection of Formula 1 engineering projects I have built to practise the
skills used in motorsport engineering: vehicle dynamics, data analysis and
Python. Each project folder contains the code or calculator, the data used,
the results, and a README explaining the objective, method, result and
limitation.

## Projects

### [Project 1: Braking Distances: Stopping from 300 km/h](01-braking-distances/)
How far does an F1 car travel while braking? Built in Excel and Python using
d = v²/2a. From 300 km/h at 5g, the car stops in 70.8 m and 1.7 s.

### [Project 2: Engine Sound Analysis: Reading RPM from Audio](02-engine-sounds/)
How fast is the engine spinning, judged only from its sound? Using the firing
frequency of a V6 four-stroke (RPM = frequency × 20), six steady slices gave
7,160–7,760 RPM, and 21 candidate gear shifts were found across the clip.

### [Project 3 — Build a Delta-Time Indicator](03-delta-time/)
A timing screen in Python comparing every lap against a reference lap, sector
by sector, with purple fastest sectors. From Verstappen's first stint at Abu
Dhabi, the theoretical best lap was 89.273 s — only 0.023 s faster than his
actual best lap of 89.296 s.

### [Project 4 — Circuit Mapping and Speed Visualisation](04-circuit-mapping/)
What does a pole lap look like as a map? Verstappen's 2025 British Grand Prix
pole lap drawn from telemetry and coloured by speed: 324 km/h at the fastest
point, 89 km/h at the Loop, and about 59% of the lap over 250 km/h, with
seven braking zones marked.

### [Project 5: Fuel Mass Flow: Powertrain Thermodynamics](05-fuel-mass-flow/)
How much useful power can be produced from a fuel flow limit of 100 kg/h?
Using a representative racing-gasoline lower heating value of 43.5 MJ/kg, the
fuel supplies 1208.3 kW of theoretical thermal power. Raising thermal
efficiency from 45% to 50% increases useful power from 543.8 kW to 604.2 kW,
a gain of 60.4 kW without burning more fuel.

### [Project 6: Ballast Optimization: Mass Distribution](06-ballast-optimization/)
Where must ballast sit to keep static front axle load inside the 44.5% to
46.0% window? Using a transparent lumped-mass model at 798 kg total mass and
a 3600 mm wheelbase, the allowable ballast position range is 809.6 mm to
1707.4 mm from the front axle, with the mid-window position at 1258.5 mm.

### [Project 7: Vehicle Physics Foundations: Weight Distribution and Load Transfer](07-vehicle-physics/)
How does load move around an F1 car under braking and cornering? Built first
in Excel and then rebuilt independently in Python, the model starts from a
45.25% front and 54.75% rear static distribution. At 5.0 g braking, the front
axle carries 86.92% of the car and the rear axle falls to 104.4 kg. In
cornering without aerodynamic downforce, the front inside wheel unloads at
about 2.19 g and the rear inside wheel at about 3.24 g.

### [Project 8: Ride Height vs. Plank Wear](08-ride-height-plank-wear/)
How low can an F1 car run before downforce pushes the plank into the track?
A Python model calculates downforce, corner loads, suspension deflection and
running clearance from 50 km/h to 350 km/h. At 300 km/h, downforce reaches
25.52 kN and the soft setup has already reached plank contact at 277.4 km/h.
The recommended stiff setup, 350 N/mm at 35.0 mm static ride height, keeps
7.7 mm clearance at 350 km/h, with calculated contact at 396.3 km/h.

### [Project 9: Downforce on Demand - Modelling a Fan Car](09-fan-car/)
What does a fan car buy, and what does it cost? Modelling the McMurtry
Speirling Goodwood prototype against a conventional wing on the same 798 kg
baseline car, the fan makes 2,000 kg of downforce at every speed while the
wing makes 80 kg at 50 km/h. The theoretical cornering advantage is 3.61g
at 50 km/h, falling to zero at 250 km/h. At the manufacturer-anchored fan
power of 59.7 kW, the power crossover sits near 150 km/h, where similar
power buys 2,000 kg of fan downforce against 720 kg from the wing.

### [Project 10: Race Podium & Points Predictor](10-podium-predictor/)
Can a model predict a podium before the race starts? Random Forest and
XGBoost classifiers were trained on every season before 2026 (27,238
driver-races, every row kept as-is) using six pre-race features only, then
tested on the complete 2026 season. XGBoost found 46 of the 69 real podiums
with a podium F1 of 0.6715, against 0.6222 for Random Forest and 0 for a
lazy always-no-podium baseline that still scores 0.8636 accuracy. Grid
position was the strongest feature.

## Tools used

Python (Pandas, Matplotlib, NumPy, SciPy, scikit-learn, XGBoost, tif1), Excel, Audacity.
