# Project 9: Downforce on Demand - Modelling a Fan Car

## Objective

The objective of this project is to model what a fan car buys, what it costs, and what it does to cornering where a conventional wing gives almost nothing. The car modelled is the McMurtry Speirling Goodwood prototype. McMurtry quotes the prototype at under 1,000 kg, with 1,000 bhp per tonne and over 2,000 kg of fan downforce available at all speeds. The production Speirling PURE is a different variant, at about 1,350 kg with a quoted 3g cornering figure, and it is used in this project only as a reality check. The two variants are not mixed.

## Method

The prototype mass is modelled as 1,000.0 kg, a rounded upper-bound assumption, because McMurtry quotes under 1,000 kg. At the quoted 1,000 bhp per tonne this gives a nominal 745.7 kW. Fan downforce is modelled as 2,000 kg, or 19,620 N, a conservative round value from the quoted over 2,000 kg.

For a like-for-like comparison, both the fan car and a conventional wing car use the same 798 kg baseline mass from the earlier projects, so only the source of downforce changes. The wing is assumed to make 2,000 kg of downforce at 250 km/h, scaling with the square of speed, with a lift-to-drag ratio of 5. Wing power cost is drag multiplied by speed. Both cars use an assumed tyre friction coefficient of 1.5, and maximum lateral acceleration is calculated as the friction coefficient multiplied by total load divided by mass.

Fan power is estimated from suction pressure, leakage flow and fan efficiency. With an assumed sealed underbody area of 2.0 square metres, the suction pressure for 2,000 kg of downforce is 9,810 Pa. At an assumed fan efficiency of 0.70, leakage flows of 0.5, 1.0 and 2.0 cubic metres per second give 7.0 kW, 14.0 kW and 28.0 kW. Those are sensitivity cases only. McMurtry states that the downforce-on-demand system uses over 80 hp of fan power, so the anchored model value is 59.7 kW, which implies a leakage flow of about 4.26 cubic metres per second under the same assumptions. The operating condition for the manufacturer's figure is not specified, so 59.7 kW is treated as a lower-bound anchor, not a measured value.

![Downforce vs. Speed](results/figure-1-downforce-vs-speed.png)

## Result

The fan makes 2,000 kg of downforce at every speed in the model, including standstill. The wing makes 0 kg at 0 km/h, 80 kg at 50 km/h, 320 kg at 100 km/h, 720 kg at 150 km/h and 2,000 kg at 250 km/h, where the two systems meet. Total load on the 798 kg comparison car is 2,798 kg throughout for the fan car, against 878 kg for the wing car at 50 km/h.

The theoretical cornering limit for the fan car is 5.26g at every speed. The wing car reaches 1.65g at 50 km/h, 2.10g at 100 km/h and 5.26g at 250 km/h. The fan advantage is therefore 3.61g at 50 km/h, shrinking to zero at 250 km/h. On a 20 metre radius corner, using the 50 km/h downforce values, the theoretical maximum speed is 64.8 km/h for the wing car and 115.6 km/h for the fan car. The 5.26g figure is a point-mass tyre-equation ceiling, not a drivable number. The production PURE, a heavier variant, is quoted at 3g, which implies a friction coefficient of 1.21 at its mass and downforce. The defensible result of this study is the difference between the two systems, not the ceiling itself.

![Cornering vs. Speed](results/figure-2-cornering-vs-speed.png)

On power, the anchored fan costs 59.7 kW for 2,000 kg of downforce at every speed. The wing costs 2.2 kW at 50 km/h but for only 80 kg of downforce, 58.9 kW at 150 km/h for 720 kg, and 272.5 kW at 250 km/h for the full 2,000 kg. Near 150 km/h the two systems cost similar power, but the fan buys 2,000 kg of downforce against the wing's 720 kg. At equal downforce at 250 km/h, the wing costs about 4.6 times the anchored fan power. Below the crossover the fan costs more power than the wing and delivers vastly more grip. Above it, the fan is both cheaper and stronger. The fan is not nearly free, and this study does not claim that it is.

![Power vs. Speed](results/figure-3-power-vs-speed.png)

The conclusion is that a fan buys speed-independent downforce, and its advantage is largest exactly where a wing is weakest, at low speed. The cost is real, about 60 kW at the manufacturer-anchored value, but at equal downforce it is several times cheaper than making the same load with a wing.

## Limitation

This is a point-mass model with a single constant friction coefficient. Real tyres lose friction coefficient as load rises, so the theoretical cornering ceiling overstates what a driver could use. Weight transfer, suspension behaviour, steering, yaw, sealing losses over bumps and kerbs, and driver limits are not included. The sealed underbody area, fan efficiency, leakage flows, wing downforce at 250 km/h and lift-to-drag ratio are stated assumptions, not measurements. The manufacturer's fan-power figure is quoted without an operating condition, so the anchored 59.7 kW is a lower bound used for comparison, and the lower sensitivity values must not be read as the car's fan power. Prototype and production figures are kept separate throughout, and no claimed figure from the unbuilt Le Pinnacle concept is used as an input. The history and regulation background is in results/history-note.md.

The results achieved are hence a fan advantage of 3.61g at 50 km/h falling to zero at 250 km/h, a power crossover near 150 km/h where similar power buys 2,000 kg of fan downforce against 720 kg from the wing, and an anchored fan cost of 59.7 kW against 272.5 kW for a wing making the same 2,000 kg at 250 km/h.
